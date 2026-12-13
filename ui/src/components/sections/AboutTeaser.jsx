import { Section } from '../ui/Section.jsx';

export function AboutTeaser() {
  return (
    <Section
      style={{
        background: 'var(--bg)',
        borderTop: '1px solid var(--line)',
        borderBottom: '1px solid var(--line)',
      }}
    >
      <div className="about-grid">
        <div>
          <span className="kicker">About FinTax Insights</span>
          <h2 style={{ fontSize: '1.9rem', margin: '10px 0 16px' }}>
            Advice you can act on, from a team of CAs who have seen it all
          </h2>
          <p className="muted">
            FinTax Insights by CA Vivek is an entity backed by a team of Chartered Accountants
            headed by <strong>CA Vivek Reddy</strong>. It brings 15 years of experience across
            direct tax, GST, FEMA, and business advisory — representing individuals, NRIs, startups,
            and established companies.
          </p>
          <p className="muted" style={{ marginTop: 10 }}>
            The entity combines rigorous technical work with plain-language advice: you will always
            know what is happening, why it matters, and what it costs.
          </p>
          <div style={{ marginTop: 22 }}>
            <a className="btn btn-navy" href="#about">
              More About Us
            </a>
          </div>
        </div>
      </div>
    </Section>
  );
}
