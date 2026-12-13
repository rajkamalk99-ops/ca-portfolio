/**
 * Primary navigation.
 *
 * Dropdown entries are derived from the practice-area content in
 * `data/services` so a tab can never drift out of sync with the services it
 * actually offers. Each child is either a link `{ label, href }` pointing at
 * the exact section on the target page (`#page/anchor`) or a `{ heading }`
 * used to separate merged practice areas.
 *
 * `match` lists extra route ids that should highlight this tab — used by the
 * merged Income Tax / GST / Compliance tab, which covers both `notices` and
 * `compliance` pages.
 */
import { notices } from './services/notices.js';
import { compliance } from './services/compliance.js';
import { planning } from './services/planning.js';
import { nri } from './services/nri.js';
import { business } from './services/business.js';
import { itemSlug } from './slug.js';

/** Grouped practice areas link to their group card. */
function groupLinks(pageKey, data) {
  return data.groups.map((group) => ({ label: group.name, href: `${pageKey}/${group.slug}` }));
}

/**
 * Flat practice areas link to the individual service card, or straight to the
 * detailed guidance when the item has one.
 */
function flatLinks(pageKey, data) {
  return data.flat.map((item) => ({
    label: item.t,
    href: data.guides?.[item.slug] ? `${pageKey}/${item.slug}` : `${pageKey}/item-${itemSlug(item)}`,
  }));
}

function linksFor(pageKey, data) {
  return data.groups ? groupLinks(pageKey, data) : flatLinks(pageKey, data);
}

function groupBySlug(data, slug) {
  return data.groups.find((group) => group.slug === slug);
}

function itemByTitle(data, title) {
  const items = data.flat || data.groups.flatMap((group) => group.items);
  return items.find((item) => item.t === title);
}

/**
 * The merged Income Tax / GST / Compliance tab is deliberately compact: one
 * entry per practice area rather than every individual service, so the
 * dropdown stays short. TDS/TCS is pulled out because it spans both direct and
 * indirect tax work.
 */
function complianceTabChildren() {
  const noticesGroup = groupBySlug(notices, 'income-tax-gst');
  const incomeTaxGroup = groupBySlug(compliance, 'income-tax');
  const gstGroup = groupBySlug(compliance, 'gst');
  const tds = itemByTitle(compliance, 'TDS/TCS Returns, Payments & Certificates');

  return [
    { heading: 'Notices & disputes' },
    { label: noticesGroup.name, href: `notices/${noticesGroup.slug}` },
    { heading: 'Routine compliance' },
    { label: incomeTaxGroup.name, href: `compliance/${incomeTaxGroup.slug}` },
    { label: 'TDS/TCS Returns & Certificates', href: `compliance/item-${itemSlug(tds)}` },
    { label: gstGroup.name, href: `compliance/${gstGroup.slug}` },
  ];
}

export const NAV = [
  {
    id: 'home',
    label: 'Home',
  },
  {
    id: 'notices',
    label: 'Income Tax, GST & Compliance',
    match: ['notices', 'compliance'],
    children: complianceTabChildren(),
  },
  {
    id: 'planning',
    label: 'Tax & Financial Planning',
    children: linksFor('planning', planning),
  },
  {
    id: 'nri',
    label: 'NRI Services',
    children: linksFor('nri', nri),
  },
  {
    id: 'business',
    label: 'Business & Corporate Services',
    children: linksFor('business', business),
  },
  {
    id: 'about',
    label: 'About Us',
  },
];
