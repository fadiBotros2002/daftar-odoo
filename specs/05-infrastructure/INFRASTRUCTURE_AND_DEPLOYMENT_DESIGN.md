# Infrastructure & Deployment Design — Daftar

**Status**: `design` proposal — **NOT IT/finance/production-approved**; **not** production-ready  
**Date**: 2026-11-28  
**Scope**: Documentation only. Read-only environment inspection. No installs, config changes, environments created, commits, or restore of `daftar_account_base`.  
**Related**: [ARCHITECTURE.md](../01-overview/ARCHITECTURE.md), [BACKUP_AND_DISASTER_RECOVERY_DESIGN.md](BACKUP_AND_DISASTER_RECOVERY_DESIGN.md), [DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md](../04-domains/DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md), [SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md](../04-domains/SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md), [IMPLEMENTATION_BLUEPRINT.md](../06-delivery/IMPLEMENTATION_BLUEPRINT.md), ADR-024  

**Secrets**: This document never records passwords, `admin_passwd`, DB credentials, or tokens. Local conf files remain untracked (KI-002).

---

## 0. Design principles

1. Separate **DEV**, **UAT**, and **PROD** (databases, filestores, configs, secrets).  
2. Treat Windows source install as a **development workstation**, not the assumed production platform.  
3. Prefer Linux for production Odoo Community (systemd + reverse proxy + PostgreSQL).  
4. Git tracks **custom code/specs**; it does **not** replace operational backups (see BDR design).  
5. Never restore `daftar_account_base` (ADR-010).  
6. Do not mark infrastructure production-ready until INFRA-* gates and restore drills pass.

---

## 1. Current environment findings (read-only, 2026-11-28)

### 1.1 Inspected artifacts

| Item | Finding |
|------|---------|
| Project root | `C:\Users\asas\Desktop\projects\Odoo\odoo-20.0` |
| Odoo source | Community tree; `odoo/release.py` → **20.0** (`version_info = (20, 0, 0, FINAL, 0, '')`) |
| Upstream remote (root) | `https://github.com/odoo/odoo.git` |
| Custom addons | `custom_addons/` — **nested Git** repo; remote GitLab `accounting.git`; contents: `specs/` + README (no installable modules yet) |
| Primary conf | `odoo20.conf` (local; contains secrets — **do not commit**) |
| Secondary conf | `odoo20_daftar_test.conf` (local test DB name `daftar_account_base_test`; secrets redacted) |
| `addons_path` | `odoo/addons`, `addons`, `custom_addons` (absolute Windows paths) — aligns KI-001 locally |
| `db_name` | `odoo_20` |
| `db_host` / port / user | `localhost` / `5432` / `odoo20` |
| `data_dir` | under local AppData `OpenERP S.A.\Odoo` (filestore + sessions) |
| Filestore | `data_dir/filestore/odoo_20` **exists** |
| HTTP | `http_interface=127.0.0.1`, `http_port=8069`, `proxy_mode=False`, `list_db=True` |
| Python runtime | **3.10.11** (this workstation) |
| Odoo declared Python | `MIN_PY_VERSION=(3,12)` … `MAX_PY_VERSION=(3,14)` in `release.py` |
| PostgreSQL | **18.4** Windows; DB `odoo_20` UTF8; collation/ctype `English_United States.1256` |
| Odoo declared PG | `MIN_PG_VERSION = 16` → PG 18 satisfies minimum |
| `venv/` | Present (local) |
| `requirements.txt` | Present (upstream pins; many markers for py≥3.11/3.12) |
| Existing INFRA/BDR specs | **None** before this task |
| Custom `.gitignore` | Ignores `*.conf`, `.env*`, dumps/backups — good for secrets |

### 1.2 Risks called out from inspection

| ID | Risk | Severity |
|----|------|----------|
| INFRA-PY-1 | Workstation Python **3.10** below Odoo 20 official minimum **3.12** | High for supportability |
| INFRA-OS-1 | DEV is Windows; production should not assume Windows | Medium |
| INFRA-LISTDB-1 | `list_db=True` OK for local; **unsafe** for internet-facing PROD | High if exposed |
| INFRA-PROXY-1 | `proxy_mode=False`; no HTTPS termination documented yet | High for PROD |
| KI-002 | Conf files with secrets live beside source tree | Medium |
| DOC-BK-1 | No formal backup/restore drill documented before this design | High before GO |

**Non-claims:** This inspection does not certify hardening, HA, or production readiness.

---

## 2. Target environments

| Env | Purpose | DB | Filestore | Who | Data policy |
|-----|---------|----|-----------|-----|-------------|
| **DEV** | Coding, unit tests, experimental modules | `odoo_dev_*` (not shared PROD) | Separate under env `data_dir` | Developers | Synthetic / anonymized; never live payroll |
| **UAT** | Acceptance, training, migration dry-runs | `odoo_uat` | Separate | Finance + IT | Sanitized copy or synthetic; refresh controlled |
| **PROD** | Live Daftar books | `odoo_prod` (name TBD) | Dedicated durable volume | Ops + break-glass admins | Live; strict ACL + backups |

### 2.1 Isolation rules

1. Distinct PostgreSQL databases (and preferably distinct roles).  
2. Distinct `data_dir` / filestore trees — **never** share filestore across envs.  
3. Distinct Odoo conf files / systemd units / containers.  
4. Distinct secrets (master password, DB password, SMTP).  
5. Network: DEV/UAT not reachable from public internet; PROD only via HTTPS reverse proxy.  
6. Production data in non-prod: only after **sanitize** procedure (strip wages, bank tokens, personal IDs where feasible) — INFRA-SANITIZE-1.

### 2.2 Configuration management

| Concern | Working recommendation |
|---------|------------------------|
| Conf templates | **`custom_addons/config/odoo.conf.example`** created (F00, 2026-11-28) — no secrets; copy locally |
| Secrets | OS secret store / env vars / vault — **not** Git (KI-002) |
| `addons_path` | Same logical order: `custom_addons`, then Community `addons` / `odoo/addons` |
| Versions | Pin Odoo source tag/commit + `custom_addons` release tag for each deploy |
| Compatibility | Document Odoo ↔ Python ↔ PostgreSQL matrix per env (INFRA-COMPAT-1) |

### 2.3 Addon / version compatibility

| Layer | Rule |
|-------|------|
| Upstream Odoo | Prefer tagged Community 20.0 maintenance commits; avoid mixing Enterprise |
| `custom_addons` | Versioned releases; never deploy unreviewed `main` to PROD |
| Standard apps | Install set recorded per env (account/analytic now; stock/HR later per KI-012/019) |
| Deprecated | `daftar_account_base` must not appear on any `addons_path` |

---

## 3. Production hosting options (Community)

Windows DEV is **not** the recommended PROD platform.

| Option | Description | Pros | Cons | Fit |
|--------|-------------|------|------|-----|
| **A. Linux VM / bare metal** | Ubuntu 24.04 LTS (or equivalent), systemd `odoo`, PostgreSQL local or sibling VM, nginx/Caddy TLS | Simple, well-documented, full control | Ops skill required; single-site unless replicated | **Recommended default** |
| **B. Docker Compose** | Official/community images + volume for filestore + Postgres | Repeatable builds; easier promotion | Need image discipline; Windows Docker ≠ PROD | Good for UAT; optional PROD |
| **C. Managed Postgres + app VM** | Cloud/managed PG; Odoo on Linux VM | DB backups/HA features from provider | Cost; data residency (INFRA-RESIDE-1) | If residency allows |
| **D. Windows Server PROD** | Mirror current DEV stack | Familiar to current workstation | Weaker Community ops ecosystem; pathing; service hardening harder | **Not preferred** |

**Working recommendation:** Option **A** for PROD; keep **Windows source + venv** for DEV; UAT as Linux VM or Compose matching PROD. Final choice = INFRA-HOST-1 (IT/management).

### 3.1 Reference PROD topology (logical)

```text
[Users] --HTTPS--> [Reverse proxy TLS]
                        |
                   [Odoo app :8069 localhost-only]
                        |
              +---------+---------+
              |                   |
        [PostgreSQL]        [Filestore volume]
```

Workers / longpolling: scale later (INFRA-SCALE-1); start single-node Community.

---

## 4. Security & operations (infra layer)

Align with [SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md](../04-domains/SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md); infra-specific:

| Control | Working design |
|---------|----------------|
| HTTPS | Terminate TLS at reverse proxy; HSTS; no plain HTTP to internet |
| `proxy_mode` | `True` behind trusted proxy only |
| `list_db` | **False** on PROD |
| Bind | App listens on localhost; proxy exposes 443 |
| Firewall | Allow 443 (and SSH admin); **deny** public 5432 / 8069 |
| DB exposure | Postgres localhost or private network only |
| Service accounts | Dedicated OS user `odoo`; least privilege on filestore |
| Admin access | Named break-glass (SEC-ADMIN-1); MFA on SSH/VPN where available |
| Logging | File + optional syslog; retain per IT policy; no secrets in logs |
| Monitoring | Disk (filestore+PG), CPU, RAM, HTTP health, cron failures |
| Alerts | Disk &lt; threshold; backup job fail; Odoo down |
| Patching | Monthly OS/PG; Odoo 20.0 security commits after UAT (INFRA-PATCH-1) |
| Jobs | Monitor `ir.cron`; alert stuck/failed |
| Incident | Severity matrix; contact tree; preserve evidence before wipe |
| Sensitive data | Payroll/accounting backups encrypted; access logged |

---

## 5. Release & promotion process

```text
Developer branch (custom_addons)
    → PR/MR review + tests
    → merge to main / release tag
    → deploy to UAT (backup UAT first)
    → UAT sign-off
    → PROD backup (DB+filestore+conf)
    → deploy PROD (addons update / install as planned)
    → smoke verify
    → rollback plan ready
```

| Step | Rule |
|------|------|
| Branches | Feature branches; protect `main` |
| Review | Second person for accounting modules |
| Tests | Module tests + selected E2E from [END_TO_END_TEST_PLAN.md](../06-delivery/END_TO_END_TEST_PLAN.md) |
| RC | Tag `vX.Y.Z` on `custom_addons`; record Odoo commit SHA |
| PROD backup | Mandatory pre-deploy — BDR design |
| Upgrade | `--stop-after-init` / module update on maintenance window |
| Verify | Login, post sample JE in UAT clone first; PROD checklist |
| Rollback | Restore DB+filestore pair OR revert addon tag + update (decision at incident) |
| Traceability | Change log ticket → Git tag → backup ID → deploy time |

**Do not deploy in this documentation task.**

---

## 6. Environment promotion of data

| Pattern | Allowed? | Notes |
|---------|----------|-------|
| PROD → UAT full clone | Conditional | Sanitize wages/bank tokens; INFRA-SANITIZE-1 |
| UAT → PROD | **No** | Never overwrite PROD with UAT |
| DEV → PROD | **No** | Code only via Git release |
| Filestore copy without DB | **No** | Breaks attachment consistency |

---

## 7. Acceptance tests (infra)

| ID | Scenario | Acceptance |
|----|----------|------------|
| T-INFRA-01 | Conf template has no secrets | Grep clean |
| T-INFRA-02 | PROD `list_db=False`, localhost bind | Conf review |
| T-INFRA-03 | Separate filestore paths DEV/UAT/PROD | Path audit |
| T-INFRA-04 | Addon path includes `custom_addons` only once | Startup log |
| T-INFRA-05 | Python/PG meet Odoo 20 mins on PROD/UAT | Version cmds |
| T-INFRA-06 | TLS certificate valid | External probe |
| T-INFRA-07 | DB port closed from internet | Port scan |
| T-INFRA-08 | Failed deploy rollback dry-run on UAT | Restored prior tag |
| T-INFRA-09 | Sanitized UAT has no live wage exports | Sample query |
| T-INFRA-10 | Secrets not in Git history of custom_addons | Scan |

---

## 8. Open decisions

| ID | Topic | Working recommendation | Blocks |
|----|-------|------------------------|--------|
| INFRA-HOST-1 | PROD host model (A/B/C/D) | **A Linux VM** | P0 / GO |
| INFRA-RESIDE-1 | Data residency / hosting location | Legal + management | GO |
| INFRA-PY-1 | Raise DEV/UAT/PROD to Python ≥3.12 | **Required** for supported Odoo 20 | P0 |
| INFRA-COMPAT-1 | Pin Odoo commit + PG major | Document matrix | P0 |
| INFRA-SANITIZE-1 | PROD→UAT scrub procedure | Define before first clone | UAT |
| INFRA-PATCH-1 | Patch cadence | Monthly + emergency | GO |
| INFRA-SCALE-1 | Workers / multi-node | Single-node first | Later |
| INFRA-RPO-1 / linked BDR | RPO target | Management | GO |
| INFRA-RTO-1 / linked BDR | RTO target | Management | GO |
| DOC-BK-1 | Backup drills | See BDR design | P0 / GO |

---

## 9. Change history

| Date | Change |
|------|--------|
| 2026-11-28 | Initial infrastructure & deployment design from read-only env inspection; DEV/UAT/PROD model; hosting options; release process; open INFRA-*. **Not** production-approved. Documentation only. |
