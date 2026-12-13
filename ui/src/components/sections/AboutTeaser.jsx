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
            One practice for your entire tax and financial journey
          </h2>
          <p className="muted">
            FinTax Insights by CA Vivek is a professional tax, financial and advisory services
            platform backed by a dedicated team of Qualified Chartered Accountants. We serve
            individuals, families, NRIs, startups and established businesses across India and
            overseas — from routine compliance and notices to planning and corporate advisory.
          </p>
          <p className="muted" style={{ marginTop: 10 }}>
            With 15+ years of professional experience, 5,000+ clients served and a pan-India virtual
            presence, we combine rigorous technical work with plain-language advice: you will always
            know what is happening, why it matters and what it costs.
          </p>
          <p className="muted" style={{ marginTop: 10 }}>
            The practice is headed by <strong>CA Vivek Reddy</strong>, a Chartered Accountant with
            over 15 years of experience across direct tax, GST, FEMA and business advisory. He leads
            the team and personally oversees complex notices, assessments and cross-border matters.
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
