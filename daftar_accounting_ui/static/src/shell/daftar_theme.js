/** @odoo-module **/
/**
 * Apply owner-configured Daftar theme CSS variables to document root.
 */

export function applyDaftarTheme(theme) {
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
        root.style.setProperty("--daftar-brand-title", `"${String(theme.brand_title).replace(/"/g, "")}"`);
    }
}

export async function loadAndApplyDaftarTheme(orm) {
    try {
        const theme = await orm.call("daftar.ui.theme", "get_theme_payload", []);
        applyDaftarTheme(theme);
        return theme;
    } catch {
        return null;
    }
}
