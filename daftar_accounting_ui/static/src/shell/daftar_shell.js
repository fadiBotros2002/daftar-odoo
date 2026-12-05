/** @odoo-module **/
/**
 * Persistent Daftar App Shell — lives on WebClient (not the homepage action).
 * Sidebar stays mounted while ActionContainer swaps native Daftar controllers.
 */
import { Component, onWillStart, proxy, useEffect, useProps } from "@odoo/owl";
import { useBus, useService } from "@web/core/utils/hooks";
import { patch } from "@web/core/utils/patch";
import { render } from "@web/owl2/utils";
import { WebClient } from "@web/webclient/webclient";
import {
    DAFTAR_APP_XMLID,
    DAFTAR_HOME_ACTION_XMLID,
    DAFTAR_HOME_TAG,
} from "@daftar_accounting_ui/shell/daftar_shell_constants";
import { applyDaftarTheme, loadAndApplyDaftarTheme } from "@daftar_accounting_ui/shell/daftar_theme";

export { DAFTAR_APP_XMLID, DAFTAR_HOME_ACTION_XMLID, DAFTAR_HOME_TAG };

const ICON_FA = {
    home: "fa-home",
    users: "fa-users",
    truck: "fa-truck",
    receipt: "fa-ticket",
    bank: "fa-university",
    badge: "fa-id-badge",
    chart: "fa-bar-chart",
    book: "fa-book",
    shield: "fa-shield",
    lock: "fa-lock",
    palette: "fa-paint-brush",
};

function isDaftarApp(app) {
    if (!app) {
        return false;
    }
    return app.xmlid === DAFTAR_APP_XMLID || app.name === "الدفتر";
}

export class DaftarShellSidebar extends Component {
    static template = "daftar_accounting_ui.DaftarShellSidebar";
    props = useProps({});

    setup() {
        this.orm = useService("orm");
        this.action = useService("action");
        this.menu = useService("menu");
        this.state = proxy({
            loading: true,
            error: null,
            data: null,
            activeNav: "home",
        });

        onWillStart(() => this.loadNav());
        useBus(this.env.bus, "ACTION_MANAGER:UPDATE", () => this.syncActiveNav());
        useBus(this.env.bus, "ACTION_MANAGER:UI-UPDATED", () => this.syncActiveNav());
        useEffect(
            () => {
                this.syncActiveNav();
            },
            () => []
        );
    }

    async loadNav() {
        this.state.loading = true;
        this.state.error = null;
        try {
            this.state.data = await this.orm.call(
                "daftar.accounting.dashboard",
                "get_workspace_data",
                []
            );
            if (this.state.data && this.state.data.theme) {
                applyDaftarTheme(this.state.data.theme);
            }
            this.syncActiveNav();
        } catch (e) {
            this.state.error = (e && e.message) || String(e);
        } finally {
            this.state.loading = false;
        }
    }

    get data() {
        return this.state.data;
    }

    get brandTitle() {
        const theme = this.state.data && this.state.data.theme;
        return (theme && theme.brand_title) || "الدفتر";
    }

    get brandSubtitle() {
        const theme = this.state.data && this.state.data.theme;
        if (theme && theme.brand_subtitle) {
            return theme.brand_subtitle;
        }
        return (this.state.data && this.state.data.company_name) || "";
    }

    iconClass(icon) {
        return ICON_FA[icon] || "fa-circle-o";
    }

    syncActiveNav() {
        const ctrl = this.action.currentController;
        const act = ctrl && ctrl.action;
        let next = "home";
        if (act) {
            if (act.tag === DAFTAR_HOME_TAG) {
                next = "home";
            } else {
                const items = (this.state.data && this.state.data.nav) || [];
                const flat = items.flatMap((s) => s.items || []);
                const match = flat.find(
                    (it) =>
                        (it.action_id && act.id === it.action_id) ||
                        (it.action_xmlid &&
                            (act.xml_id === it.action_xmlid || act.xmlid === it.action_xmlid))
                );
                if (match) {
                    next = match.id;
                }
            }
        }
        if (this.state.activeNav !== next) {
            this.state.activeNav = next;
        }
    }

    ensureDaftarApp() {
        const apps = this.menu.getApps() || [];
        const daftar = apps.find((a) => isDaftarApp(a));
        if (daftar) {
            this.menu.setCurrentMenu(daftar);
        }
    }

    async onNavClick(item) {
        if (!item) {
            return;
        }
        this.state.activeNav = item.id;
        this.ensureDaftarApp();
        try {
            if (item.kind === "workspace") {
                await this.action.doAction(DAFTAR_HOME_ACTION_XMLID, {
                    clearBreadcrumbs: true,
                });
                return;
            }
            if (item.action_id) {
                await this.action.doAction(item.action_id, { clearBreadcrumbs: true });
                return;
            }
            if (item.action_xmlid) {
                await this.action.doAction(item.action_xmlid, { clearBreadcrumbs: true });
            }
        } catch (e) {
            this.state.error = (e && e.message) || String(e);
        }
    }

}

patch(WebClient, {
    components: {
        ...WebClient.components,
        DaftarShellSidebar,
    },
});

patch(WebClient.prototype, {
    setup() {
        super.setup(...arguments);
        this.daftarShell = proxy({
            active: false,
            sidebarOpen: true,
            themeLoaded: false,
        });
        const sync = () => this._daftarSyncShell();
        useBus(this.env.bus, "MENUS:APP-CHANGED", sync);
        useBus(this.env.bus, "ACTION_MANAGER:UPDATE", sync);
        useBus(this.env.bus, "ACTION_MANAGER:UI-UPDATED", sync);
        useBus(this.env.bus, "WEB_CLIENT_READY", sync);
    },

    get daftarShellActive() {
        return this.daftarShell.active;
    },

    get daftarSidebarOpen() {
        return this.daftarShell.sidebarOpen;
    },

    toggleDaftarSidebar() {
        this.daftarShell.sidebarOpen = !this.daftarShell.sidebarOpen;
        render(this);
    },

    async _daftarSyncShell() {
        const app = this.menuService.getCurrentApp();
        const active = isDaftarApp(app);
        const changed = this.daftarShell.active !== active;
        this.daftarShell.active = active;
        document.body.classList.toggle("o_daftar_shell_mode", active);
        if (active && (changed || !this.daftarShell.themeLoaded)) {
            const orm = this.env.services.orm;
            if (orm) {
                await loadAndApplyDaftarTheme(orm);
                this.daftarShell.themeLoaded = true;
            }
        }
        if (changed) {
            render(this);
        }
    },
});
