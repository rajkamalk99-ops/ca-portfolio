/**
 * Single source of truth for entity details shown across the site.
 * Update contact info, availability and service reach here.
 */
export const SITE = {
  name: 'FinTax Insights',
  tagline: 'by CA Vivek',
  logo: '/assets/logo.png',
  phone: '+91-7799481603',
  phoneHref: 'tel:+917799481603',
  email: 'supportteam@fintaxinsightsbycavivek.com',
  hours: '24×7 — enquiries and document sharing',
  footerBlurb:
    'Clear, practical and timely tax advice for individuals, families, NRIs, startups and established businesses. From routine compliance to complex disputes — one entity for your entire tax journey.',
  copyright:
    '© 2026 FinTax Insights by CA Vivek. All rights reserved. · Professional tax, financial and advisory services delivered by qualified Chartered Accountants.',
  reach: [
    'Available across all metropolitan cities in India',
    'Digitally available worldwide — video and phone consultations',
    'Reachable 24×7 for enquiries and document sharing',
  ],
};

export const TRUST_STATS = [
  { value: '15', suffix: '+', label: 'Years of professional experience' },
  { value: '5,000', suffix: '+', label: 'Clients served across categories' },
  { value: '800', suffix: '+', label: 'Notices & disputes resolved' },
];

export const HERO_BADGES = [
  'Income Tax & GST Notices',
  'ITR, TDS & GST Compliance',
  'Property & Capital Gains Tax',
  'HNI & Family Tax Planning',
  'NRI Taxation & FEMA Repatriation',
  'Incorporation, Audit & ROC',
  'Virtual CFO & Business Restructuring',
];

export const PATHWAYS = [
  {
    icon: '📨',
    title: 'Income Tax & GST Notices',
    text: 'Notices, scrutiny, demands, disputes, assessments and appeals — responded to with precision and filed on time.',
    to: '#notices',
  },
  {
    icon: '🗂️',
    title: 'Tax Compliance',
    text: 'ITR filing, advance tax, TDS/TCS, GST returns and registrations — routine obligations handled reliably, year-round.',
    to: '#compliance',
  },
  {
    icon: '🎯',
    title: 'Tax & Financial Planning',
    text: 'Personal, couple and family planning — cash flow, investments, insurance, education and retirement, tax-efficiently.',
    to: '#planning',
  },
  {
    icon: '✈️',
    title: 'NRI Services',
    text: 'NRI taxation, FEMA, DTAA, property transactions, repatriation and foreign asset disclosures — across borders.',
    to: '#nri',
  },
  {
    icon: '🏢',
    title: 'Business & Corporate Services',
    text: 'Incorporation, bookkeeping, audit, ROC compliance, GST advisory and virtual CFO — from setup to scale.',
    to: '#business',
  },
];
