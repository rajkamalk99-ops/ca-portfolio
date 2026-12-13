import { SITE } from '../../data/site.js';

const SERVICE_LINKS = [
  ['Income Tax & GST Notices', '#notices'],
  ['Tax Compliance', '#compliance'],
  ['Tax & Financial Planning', '#planning'],
  ['NRI Services', '#nri'],
  ['Business & Corporate', '#business'],
];

const ENTITY_LINKS = [
  ['About Us', '#about'],
  ['Tax Insights', '#home'],
  ['Book Consultation', '#consult'],
  ['Where We Work', '#about'],
];

export function Footer() {
  return (
    <footer>
      <div className="container">
        <div className="foot-grid">
          <div>
            <h4>
              {SITE.name} {SITE.tagline}
            </h4>
            <p className="small">{SITE.footerBlurb}</p>
          </div>
          <div>
            <h4>Services</h4>
            {SERVICE_LINKS.map(([label, href]) => (
              <a href={href} key={label}>
                {label}
              </a>
            ))}
          </div>
          <div>
            <h4>Entity</h4>
            {ENTITY_LINKS.map(([label, href]) => (
              <a href={href} key={label}>
                {label}
              </a>
            ))}
          </div>
          <div>
            <h4>Contact</h4>
            <a href={SITE.phoneHref}>{SITE.phone}</a>
            <a href={`mailto:${SITE.email}`}>{SITE.email}</a>
            <a href="#consult">Request a callback</a>
          </div>
        </div>
        <div className="foot-bottom">{SITE.copyright}</div>
      </div>
    </footer>
  );
}
