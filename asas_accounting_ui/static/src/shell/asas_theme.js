/** @odoo-module **/
/**
 * Apply owner-configured ASAS theme CSS variables to document root.
 */

export function applyAsasTheme(theme) {
    if (!theme || typeof theme !== "object") {
        return;
    }
    const root = document.documentElement;
    const css = theme.css || {};
    for (const [key, value] of Object.entries(css)) {
        if (key && value) {
            root.style.setProperty(key, value);
        }
    }
    if (theme.brand_title) {
        root.style.setProperty("--asas-brand-title", `"${String(theme.brand_title).replace(/"/g, "")}"`);
    }
}

export async function loadAndApplyAsasTheme(orm) {
    try {
        const theme = await orm.call("asas.ui.theme", "get_theme_payload", []);
        applyAsasTheme(theme);
        return theme;
    } catch {
        return null;
    }
}
