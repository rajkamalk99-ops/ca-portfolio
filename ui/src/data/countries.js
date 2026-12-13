/**
 * Regions offered in the consultation form. `dial` is the international calling
 * code prefilled into the phone field when a region is chosen; the visitor can
 * still edit the number. India is first because it is the default.
 */
export const COUNTRIES = [
  { iso2: 'IN', name: 'India', dial: '+91' },
  { iso2: 'US', name: 'United States', dial: '+1' },
  { iso2: 'GB', name: 'United Kingdom', dial: '+44' },
  { iso2: 'FR', name: 'France', dial: '+33' },
  { iso2: 'DE', name: 'Germany', dial: '+49' },
  { iso2: 'EU', name: 'Other European Union', dial: '+' },
  { iso2: 'AU', name: 'Australia', dial: '+61' },
  { iso2: 'ME', name: 'Middle East', dial: '+971' },
  { iso2: 'OT', name: 'Others', dial: '+' },
];

export const DEFAULT_COUNTRY = 'IN';

export function countryByIso(iso2) {
  return COUNTRIES.find((country) => country.iso2 === iso2) || COUNTRIES[0];
}
