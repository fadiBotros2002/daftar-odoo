/** @odoo-module **/
/**
 * Native nested Dropdown opens on mouseenter. For the user-menu IM status
 * (Online / Away / DND / Offline), require an explicit click instead.
 * Does not change Odoo core files — patches Dropdown for this menuClass only.
 */
import { Dropdown } from "@web/core/dropdown/dropdown";
import { patch } from "@web/core/utils/patch";

function isImStatusMenu(menuClass) {
    if (!menuClass) {
        return false;
    }
    if (typeof menuClass === "string") {
        return menuClass.includes("o-mail-ImStatusDropdown");
    }
    if (typeof menuClass === "object") {
        return Boolean(menuClass["o-mail-ImStatusDropdown"]);
    }
    return false;
}

patch(Dropdown.prototype, {
    handleMouseEnter() {
        if (isImStatusMenu(this.props.menuClass)) {
            return;
        }
        return super.handleMouseEnter(...arguments);
    },
});
