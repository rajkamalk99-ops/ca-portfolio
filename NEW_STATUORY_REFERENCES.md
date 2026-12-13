# Statutory References Inventory

Every section, form, schedule and rule cited in the website content, with its
current location in the source. Use this as the checklist when the Income-tax
Act numbering changes.

All content lives in `ui/src/data/` and `ui/src/components/`. There are **no**
statutory references in `app/` or `tests/`.

Last audited: 2026-12-13

---

## 1. Income-tax Act sections

| Section (2025 Act) | Legacy (1961 Act) | File | Line | Context |
|---|---|---|---|---|
| 270(1) | 143(1) | `ui/src/data/articles.js` | 12 | Case study title — intimation / demand |
| 270(8) | 143(2) | `ui/src/components/BookingForm.jsx` | 189 | Textarea placeholder example |
| 287 | 154 | `ui/src/data/articles.js` | 14 | Rectification of a 270(1) demand |
| 287 | 154 | `ui/src/data/services/notices.js` | 43 | Rectification petitions |
| 424 / 425 | 234B / 234C | `ui/src/data/articles.js` | 33, 35 | Advance-tax interest |
| 424 / 425 | 234B / 234C | `ui/src/data/services/compliance.js` | 27 | Advance-tax interest avoidance |
| 63 | 44AB | `ui/src/data/services/business.js` | 101 | Tax audit |
| 22 | 24(b) | `ui/src/data/services/planning.js` | 85, 116 | Interest on loan for self-occupied house |
| 123 + Schedule XV | 80C | `ui/src/data/services/planning.js` | 86, 116 | Principal / stamp duty / registration deduction |
| 82 | 54 | `ui/src/data/services/planning.js` | 96, 158 | Reinvestment in residential house |
| 85 | 54EC | `ui/src/data/services/planning.js` | 96, 158 | Capped bonds |
| 86 | 54F | `ui/src/data/services/planning.js` | 96, 158 | Reinvestment exemption |
| 197 | 112 | `ui/src/data/services/planning.js` | 157 | LTCG at 12.5% without indexation |
| 393(1) [Table: Sl. No. 3(i)] | 194-IA | `ui/src/data/services/planning.js` | 75, 159 | 1% TDS on immovable property |
| 393(1) [Table: Sl. No. 2(ii)] | 194-I | `ui/src/data/services/planning.js` | 148 | 10% TDS on rent |
| 92(2)(m) / 92(3) | 56(2)(x) | `ui/src/data/services/planning.js` | 160 | Gifts to relatives |

## 2. Forms (Income-tax Rules, 2026)

| Form (2026 Rules) | Legacy Form | File | Line | Context |
|---|---|---|---|---|
| Form 44 | Form 67 | `ui/src/data/services/nri.js` | 35, 77 | DTAA / foreign tax credit claim |
| Form 141 | Form 26QB | `ui/src/data/services/planning.js` | 77, 106 | TDS return for property purchase |
| Form 128 | Form 13 | `ui/src/data/articles.js` | 28 | Lower-deduction certificate (NRI sale) |
| Form 145 / 146 | Form 15CA / 15CB | `ui/src/data/services/nri.js` | 81 | Repatriation |
| Form 130 / 131 | Form 16 / 16A | `ui/src/data/services/compliance.js` | 31, 64 | TDS certificates |
| Form 168 | Form 26AS | `ui/src/data/articles.js` | 13 | Annual tax credit statement |

## 3. Schedules and rules

| Reference | File | Line | Context |
|---|---|---|---|
| Schedule FA | `ui/src/data/services/nri.js` | 43 | Foreign asset disclosure |
| Schedule AL | `ui/src/data/services/planning.js` | 167 | High-value asset disclosure |
| Schedule XV | `ui/src/data/services/planning.js` | 86, 116 | Deduction list for Section 123 |
| Rule 36(4) | `ui/src/data/services/notices.js` | 63 | GST input tax credit restriction |

---

## 4. Migration status

### Already on the 2025 Act / 2026 Rules numbering

| Old | New | Status |
|---|---|---|
| 194-IA | 393(1) [Table: Sl. No. 3(i)] | Done |
| Form 26QB | Form 141 | Done |
| Form 16B | Form 132 | Not cited on the site |
| Form 67 | Form 44 | Done |
| 112 | 197 | Done |
| 54 | 82 | Done |
| 54F | 86 | Done |
| 54EC | 85 | Done |
| 56(2)(x) | 92(2)(m) & 92(3) | Done |
| 24(b) | 22 | Done |
| 80C | 123 read with Schedule XV | Done |

### Pending remap in source files (1961 Act / 1962 Rules → 2025 Act / 2026 Rules)

| Old | New | File | Line | Context |
|---|---|---|---|---|
| 143(1) | 270(1) | `ui/src/data/articles.js` | 12 | Intimation / demand |
| Form 26AS | Form 168 | `ui/src/data/articles.js` | 13 | Annual tax credit statement |
| 154 | 287 | `ui/src/data/articles.js` | 14 | Rectification |
| Form 13 | Form 128 | `ui/src/data/articles.js` | 28 | Lower-deduction certificate |
| 234B / 234C | 424 / 425 | `ui/src/data/articles.js` | 33, 35 | Advance-tax interest |
| 143(2) | 270(8) | `ui/src/components/BookingForm.jsx` | 189 | Notice example |
| 154 | 287 | `ui/src/data/services/notices.js` | 43 | Rectification |
| 234B / 234C | 424 / 425 | `ui/src/data/services/compliance.js` | 27 | Advance-tax interest |
| Form 16 / 16A | Form 130 / 131 | `ui/src/data/services/compliance.js` | 31, 64 | TDS certificates |
| 44AB | 63 | `ui/src/data/services/business.js` | 101 | Tax audit |
| 194-I | 393(1) [Table: Sl. No. 2(ii)] | `ui/src/data/services/planning.js` | 148 | TDS on rent |
| Form 15CA / 15CB | Form 145 / 146 | `ui/src/data/services/nri.js` | 81 | Repatriation |

### Not Income-tax Act — leave as-is

- **Rule 36(4)** — CGST Rules, 2017.
- **Schedule FA / Schedule AL** — Income-tax Return schedules, not Act sections.

---

## 5. How to apply an update

1. Edit the file and line listed above. Content is plain strings in JS data
   modules, so a targeted `sed` or `edit` is enough.
2. Keep the wording consistent across duplicates — the same section often
   appears in both a service card and an FAQ on the same page.
3. Rebuild the frontend:

   ```bash
   cd ui && npm run build
   ```

4. Verify the rendered page, not just the source:

   ```bash
   grep -rn --exclude-dir=node_modules --exclude-dir=assets \
     "Section 143\|Section 154\|234B\|234C\|44AB\|194-I\|Form 13\b\|Form 15C\|Form 16\b\|Form 16A\|Form 26AS\|Form 67\|194-IA" ui/src app tests
   ```

   Then load the affected route (`#planning`, `#nri`, `#notices`,
   `#compliance`, `#business`, `#home`) and confirm the new reference renders
   and the old one is gone.

## 6. Reference mapping (1961 Act → 2025 Act)

| Old (1961 Act) | New (2025 Act) | Subject |
|---|---|---|
| 24(b) | 22 | Interest on borrowed capital |
| 44AB | 63 | Tax audit of accounts |
| 54 | 82 | Exemption on reinvestment in a residential house |
| 54EC | 85 | Capped bonds |
| 54F | 86 | Exemption for a non-residential asset holder |
| 56(2)(x) | 92(2)(m) & 92(3) | Gifts and transfers without consideration |
| 72 | 112 | Carry forward and set-off of business losses |
| 80C | 123 read with Schedule XV | Specified investments and payments |
| 115B, 115BB, 115BBF, 115BBG, 115BBH, 115BBJ | 194 | Special rates — lottery, patents, carbon credits, VDA |
| 112 | 197 | Tax on long-term capital gains |
| 143(1) | 270(1) | Summary assessment / intimation |
| 143(2) | 270(8) | Notice for scrutiny assessment |
| 154 | 287 | Rectification of mistake apparent from record |
| 194 | 393 | TDS, consolidated into a table-based framework |
| 194-I | 393(1) [Table: Sl. No. 2(ii)] | TDS on rent |
| 194-IA | 393(1) [Table: Sl. No. 3(i)] | TDS on immovable property |
| 234B / 234C | 424 / 425 | Interest for default / deferment of advance tax |
