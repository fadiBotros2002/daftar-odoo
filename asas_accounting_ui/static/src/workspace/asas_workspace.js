/** @odoo-module **/
/**
 * ASAS homepage content — rendered inside the persistent App Shell outlet.
 */
import { Component, onWillStart, proxy, useProps } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";
import { standardActionServiceProps } from "@web/webclient/actions/action_plugin";
import { ASAS_APP_XMLID } from "@asas_accounting_ui/shell/asas_shell_constants";

export class AsasWorkspace extends Component {
    static template = "asas_accounting_ui.AsasWorkspace";
    props = useProps(standardActionServiceProps);

    setup() {
        this.orm = useService("orm");
        this.action = useService("action");
        this.menu = useService("menu");
        this.state = proxy({
            loading: true,
            error: null,
            data: null,
        });
        onWillStart(() => this.loadData());
    }

    get display() {
        return {
            controlPanel: false,
        };
    }

    async loadData() {
        this.state.loading = true;
        this.state.error = null;
        try {
            this.state.data = await this.orm.call(
                "asas.accounting.dashboard",
                "get_workspace_data",
                []
            );
        } catch (e) {
            this.state.error = (e && e.message) || String(e);
        } finally {
            this.state.loading = false;
        }
    }

    get data() {
        return this.state.data;
    }

    formatAmount(value) {
        if (value === null || value === undefined) {
            return "—";
        }
        return Number(value).toLocaleString("en-US", {
            minimumFractionDigits: 2,
            maximumFractionDigits: 2,
        });
    }

    ensureAsasApp() {
        const apps = this.menu.getApps() || [];
        const asas = apps.find(
            (a) => a.xmlid === ASAS_APP_XMLID || a.name === "محاسبة أساس"
        );
        if (asas) {
            this.menu.setCurrentMenu(asas);
        }
    }

    async onQueueClick(queue) {
        if (!queue || !queue.action_xmlid) {
            return;
        }
        await this.openXmlAction(queue.action_xmlid, queue.domain || null);
    }

    async onQuickAction(qa) {
        if (!qa || !qa.action_xmlid) {
            return;
        }
        this.ensureAsasApp();
        if (qa.views_form) {
            const act = await this.action.loadAction(qa.action_xmlid);
            await this.action.doAction({
                ...act,
                views: [
                    [false, "form"],
                    [false, "list"],
                ],
                view_mode: "form",
                target: "current",
            });
            return;
        }
        await this.openXmlAction(qa.action_xmlid);
    }

    async openXmlAction(xmlid, domain = null) {
        this.ensureAsasApp();
        try {
            const act = await this.action.loadAction(xmlid);
            if (domain && Array.isArray(domain) && domain.length) {
                await this.action.doAction({
                    ...act,
                    domain,
                });
            } else {
                await this.action.doAction(act);
            }
        } catch (e) {
            this.state.error = (e && e.message) || String(e);
        }
    }
}

registry.category("actions").add("asas_workspace", AsasWorkspace);
