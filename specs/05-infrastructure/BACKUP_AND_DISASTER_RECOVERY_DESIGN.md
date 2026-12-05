# Backup & Disaster Recovery Design — Daftar

**Status**: `design` proposal — **NOT IT/finance/production-approved**; **not** production-ready  
**Date**: 2026-11-28  
**Scope**: Documentation only. Complements [INFRASTRUCTURE_AND_DEPLOYMENT_DESIGN.md](INFRASTRUCTURE_AND_DEPLOYMENT_DESIGN.md). No backup jobs implemented in this task.  
**Related**: DOC-BK-1, ADR-023/024, [DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md](../04-domains/DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md), [OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md](../04-domains/OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md), [SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md](../04-domains/SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md)  

**Never restore `daftar_account_base`.** Git is **not** an operational backup of the database or filestore.

---

## 0. Scope of what must be backed up

| Asset | Why | Method (working) |
|-------|-----|------------------|
| PostgreSQL database | Books, masters, `ir.attachment` metadata | `pg_dump` custom format (`-Fc`) or base backup + WAL (PITR) |
| Odoo filestore | Binary attachment content under `data_dir/filestore/<db>` | File-level sync/archive **paired** with DB dump |
| Custom addons source | Business logic | Git tags **plus** periodic archive of release tarball |
| Configuration | Conf templates, nginx, systemd | Versioned templates; **secrets** via vault export procedure (encrypted) |
| Encryption keys / certificates | TLS, disk crypto | Secure escrow (IT) — not in Git |

Sessions directory is **not** a recovery critical asset (users re-login).

---

## 1. Consistency: database ↔ filestore

Odoo stores attachment **metadata** in PostgreSQL (`ir.attachment`) and **bytes** in the filestore (or DB storage if configured — Daftar default is filesystem under `data_dir`).

| Rule | Detail |
|------|--------|
| **Atomic pair** | Every recoverable backup set is a **matched** DB dump + filestore snapshot taken within a short quiesce window |
| **Label** | Same backup ID / timestamp on both artifacts |
| **Never** | Restore DB alone against a newer/older filestore (or vice versa) for production recovery |
| **Quiesce** | Prefer Odoo maintenance mode / stop workers during PROD snapshot; or use FS/DB consistent snapshot tech |
| **Verify** | After restore drill: open sample attachments (invoice PDF, employee file) |

This is the operational realization of **DOC-BK-1**.

---

## 2. Backup architecture

### 2.1 PostgreSQL

| Mode | Use | Notes |
|------|-----|-------|
| **Logical dump** (`pg_dump -Fc`) | Daily + pre-deploy | Simple; portable; good default for single-node Community |
| **PITR** (base backup + WAL archive) | Optional later | Lower RPO; more ops complexity — INFRA-PITR-1 |

Working schedule (adjust after RPO decision):

| Job | Frequency | Retention (working) |
|-----|-----------|---------------------|
| Full logical dump | Daily off-peak | 30 daily |
| Weekly full | Weekly | 12 weeks |
| Monthly full | Monthly | 12 months (or per legal archive policy) |
| Pre-deploy / pre-migration | On-demand | Keep until next successful release + 14 days |

**Encryption:** Encrypt dump files at rest (e.g. age/gpg/OS volume crypto) before offsite.  
**Access:** Backup role with read-only dump privileges; restore role break-glass only.

### 2.2 Filestore

| Job | Frequency | Method |
|-----|-----------|--------|
| Paired with daily dump | Daily | `robocopy`/rsync/`tar` of `filestore/<dbname>` immediately after dump, or volume snapshot |
| Pre-deploy | On-demand | Same pairing |

Store under path pattern: `backups/<env>/<backup_id>/db.dump` + `filestore.tar.zst`.

### 2.3 Source & config

| Asset | Backup |
|-------|--------|
| `custom_addons` | Git remote (GitLab) + annotated tags; optional monthly tarball of tagged tree |
| Upstream Odoo | Record commit SHA used in PROD; do not treat full Odoo clone as sole recovery of business data |
| Conf | Example in Git; live secrets encrypted backup only |

### 2.4 Offsite & media

| Tier | Working design |
|------|----------------|
| On-server | Last N days for fast restore |
| Offsite / second site | Daily copy (encrypted) — INFRA-OFFSITE-1 (location TBD residency) |
| Immutable / WORM optional | Against ransomware — INFRA-IMMUT-1 |

### 2.5 Verification

| Check | Cadence |
|-------|---------|
| Dump file size & checksum logged | Every job |
| `pg_restore --list` / test restore to scratch DB | Weekly automated preferred |
| Full UAT restore drill (DB+filestore+attachment open) | **Quarterly minimum**; before GO-LIVE once |
| Alert on job failure | Same day |

### 2.6 Failure notifications

- Job exit ≠ 0 → email/SMS/ticket to IT on-call.  
- Missing checksum / empty dump → treat as failure.  
- Disk full on backup volume → critical alert (also infra monitoring).

### 2.7 Access restrictions

- Backup storage readable by backup service account + designated IT only.  
- Finance may request restore via ticket; they do not hold raw dump keys by default (SEC).  
- Payroll dumps treated as highly confidential.

---

## 3. Distinguishing recovery modes

| Mode | Meaning | Typical use |
|------|---------|-------------|
| **Backup restore** | Load paired dump + filestore to a target env | Corruption, deletion, disaster |
| **Rollback** | Undo a failed release (prior addon tag and/or prior backup set) | Bad module upgrade |
| **PITR** | Replay WAL to a timestamp | Accidental delete discovered quickly (if WAL enabled) |
| **High availability** | Hot standby / failover | Continuity without restore — **out of scope** for Phase 1; not a substitute for backups |

Daftar Phase 1 working posture: **backups + tested restore**; HA deferred (INFRA-HA-1).

---

## 4. Disaster recovery

### 4.1 RPO / RTO (management decisions)

| Metric | Meaning | Status |
|--------|---------|--------|
| **RPO** | Maximum acceptable data loss (time) | **Open** — INFRA-RPO-1 |
| **RTO** | Maximum acceptable downtime to restored service | **Open** — INFRA-RTO-1 |

Working *illustrative* targets for discussion only (not approved): RPO ≤ 24h (daily backup); RTO ≤ 8–24h (single-node restore). Management must set real values before GO.

### 4.2 Recovery procedures (high level)

**A. Full environment restoration (new host)**

1. Provision OS per INFRA design; install PG + Python ≥3.12 + Odoo commit SHA + `custom_addons` tag.  
2. Restore PostgreSQL dump to empty DB.  
3. Restore filestore to configured `data_dir/filestore/<db>`.  
4. Place conf (secrets from vault); start Odoo; verify login.  
5. Open sample attachments; run smoke accounting report.  
6. Record backup ID, times, operator, sign-off.

**B. Database + filestore matching**

- Always restore the **same backup_id** pair.  
- If mismatch suspected: stop; do not partial-fix PROD.

**C. Failed upgrade**

1. Stop app.  
2. Prefer restore of pre-upgrade backup_id (DB+filestore).  
3. Redeploy previous addon tag / Odoo SHA.  
4. Document root cause before retry.

**D. Corrupted database**

1. Isolate host (no further writes if possible).  
2. Preserve failing files for forensics.  
3. Restore last known-good paired backup to clean volume/DB.  
4. If PITR available and RPO requires: recover to timestamp before corruption.

**E. Accidental data deletion**

1. Freeze related operations.  
2. Estimate deletion time → choose dump before event or PITR.  
3. Prefer restore to **side DB**, extract needed rows/attachments, merge carefully — or full restore if catastrophic.  
4. Never “fix” `daftar_account_base` or unrelated legacy DBs into PROD.

**F. Missing / damaged filestore**

1. Confirm DB still healthy.  
2. Restore filestore from **matching** backup_id.  
3. If only newer DB exists: accept attachment gaps or restore older paired set (business decision).  
4. Document broken `ir.attachment` store_fnames.

### 4.3 Restoration test frequency

| Drill | Frequency | Evidence |
|-------|-----------|----------|
| File integrity / list dump | Weekly | Log + checksum |
| Scratch DB restore | Monthly | Ticket with duration |
| Full UAT paired restore + attachment check | Quarterly | Signed checklist |
| Pre-GO full drill | Once before production accounting GO | Management sign-off |

### 4.4 Evidence & sign-off

Restore report includes: backup_id, env, start/end timestamps, measured RTO, operator, verifier, defects, pass/fail. Finance/IT sign for GO-related drills.

---

## 5. Operations security for backups

- Encrypt in transit (SCP/SFTP/HTTPS) and at rest.  
- Separate backup network credentials from Odoo admin.  
- Rotate encryption keys per IT policy.  
- Do not email unencrypted dumps.  
- Retain dumps that contain personal/payroll data per retention + privacy — align DOC retention; do not keep forever “just in case” without policy (INFRA-RET-1).

---

## 6. Acceptance tests (backup & DR)

| ID | Scenario | Acceptance |
|----|----------|------------|
| T-BDR-01 | Daily dump job produces non-empty encrypted artifact | Size + decrypt test |
| T-BDR-02 | Filestore archive pairs with same backup_id | Manifest match |
| T-BDR-03 | Restore DB to scratch; Odoo starts | Login OK |
| T-BDR-04 | Restore filestore; open 3 sample attachments | Files download |
| T-BDR-05 | Deliberately mismatched filestore detected | Checklist fails closed |
| T-BDR-06 | Backup failure notification fires | Alert received |
| T-BDR-07 | Corrupt dump detected (checksum) | Job marked failed |
| T-BDR-08 | Pre-deploy backup then rollback on UAT | Prior state restored |
| T-BDR-09 | PROD data not leaking into public backup share | ACL review |
| T-BDR-10 | Measured restore time vs RTO target | Report filed |
| T-BDR-11 | Secrets absent from backup scripts in Git | Scan |
| T-BDR-12 | Version compatibility: restored DB runs on pinned Odoo SHA | Smoke |

---

## 7. Open decisions / blockers

| ID | Topic | Blocks |
|----|-------|--------|
| INFRA-RPO-1 | Approved RPO | GO / backup schedule |
| INFRA-RTO-1 | Approved RTO | GO / staffing |
| INFRA-OFFSITE-1 | Offsite location & residency | GO |
| INFRA-PITR-1 | Enable WAL PITR? | Optional depth |
| INFRA-IMMUT-1 | Immutable backup tier? | Ransomware posture |
| INFRA-HA-1 | HA vs restore-only | Continuity investment |
| INFRA-RET-1 | Backup retention vs legal archive | Compliance |
| DOC-BK-1 | First successful paired restore drill | P0 / GO |

---

## 8. Change history

| Date | Change |
|------|--------|
| 2026-11-28 | Initial backup & DR design: paired DB+filestore, schedules, verification, RPO/RTO as open management decisions, recovery playbooks, tests. Documentation only — not production-approved. |
