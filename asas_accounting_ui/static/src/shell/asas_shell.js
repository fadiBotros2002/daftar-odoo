/** @odoo-module **/
/**
 * Persistent ASAS App Shell — lives on WebClient (not the homepage action).
 * Sidebar stays mounted while ActionContainer swaps native ASAS controllers.
 */
import { Component, onWillStart, proxy, useEffect, useProps } from "@odoo/owl";
import { useBus, useService } from "@web/core/utils/hooks";
import { patch } from "@web/core/utils/patch";
import { render } from "@web/owl2/utils";
import { WebClient } from "@web/webclient/webclient";
import {
    ASAS_APP_XMLID,
    ASAS_HOME_ACTION_XMLID,
    ASAS_HOME_TAG,
} from "@asas_accounting_ui/shell/asas_shell_constants";
import { applyAsasTheme, loadAndApplyAsasTheme } from "@asas_accounting_ui/shell/asas_theme";

export { ASAS_APP_XMLID, ASAS_HOME_ACTION_XMLID, ASAS_HOME_TAG };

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

function isAsasApp(app) {
    if (!app) {
        return false;
    }
    return app.xmlid === ASAS_APP_XMLID || app.name === "محاسبة أساس";
}

export class AsasShellSidebar extends Component {
    static template = "asas_accounting_ui.AsasShellSidebar";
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
                "asas.accounting.dashboard",
                "get_workspace_data",
                []
            );
            if (this.state.data && this.state.data.theme) {
                applyAsasTheme(this.state.data.theme);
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
        return (theme && theme.brand_title) || "محاسبة أساس";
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
            if (act.tag === ASAS_HOME_TAG) {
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

    ensureAsasApp() {
        const apps = this.menu.getApps() || [];
        const asas = apps.find((a) => isAsasApp(a));
        if (asas) {
            this.menu.setCurrentMenu(asas);
        }
    }

    async onNavClick(item) {
        if (!item) {
            return;
        }
        this.state.activeNav = item.id;
        this.ensureAsasApp();
        try {
            if (item.kind === "workspace") {
                await this.action.doAction(ASAS_HOME_ACTION_XMLID, {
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
        AsasShellSidebar,
    },
});

patch(WebClient.prototype, {
    setup() {
        super.setup(...arguments);
        this.asasShell = proxy({
            active: false,
            sidebarOpen: true,
            themeLoaded: false,
        });
        const sync = () => this._asasSyncShell();
        useBus(this.env.bus, "MENUS:APP-CHANGED", sync);
        useBus(this.env.bus, "ACTION_MANAGER:UPDATE", sync);
        useBus(this.env.bus, "ACTION_MANAGER:UI-UPDATED", sync);
        useBus(this.env.bus, "WEB_CLIENT_READY", sync);
    },

    get asasShellActive() {
        return this.asasShell.active;
    },

    get asasSidebarOpen() {
        return this.asasShell.sidebarOpen;
    },

    toggleAsasSidebar() {
        this.asasShell.sidebarOpen = !this.asasShell.sidebarOpen;
        render(this);
    },

    async _asasSyncShell() {
        const app = this.menuService.getCurrentApp();
        const active = isAsasApp(app);
        const changed = this.asasShell.active !== active;
        this.asasShell.active = active;
        document.body.classList.toggle("o_asas_shell_mode", active);
        if (active && (changed || !this.asasShell.themeLoaded)) {
            const orm = this.env.services.orm;
            if (orm) {
                await loadAndApplyAsasTheme(orm);
                this.asasShell.themeLoaded = true;
            }
        }
        if (changed) {
            render(this);
        }
    },
});
