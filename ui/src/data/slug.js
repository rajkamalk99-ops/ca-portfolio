/**
 * Stable anchor ids for service items. Shared by the navigation data and the
 * service pages so a nav link and the section it targets always agree.
 */
export function slugify(text) {
  return String(text)
    .toLowerCase()
    .replace(/&/g, ' and ')
    .replace(/['’]/g, '')
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '');
}

/** Anchor id for a single service card, e.g. `item-property-purchases`. */
export function itemSlug(item) {
  return item.slug || slugify(item.t);
}
