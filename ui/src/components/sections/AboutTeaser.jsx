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
          <span className="kicker">About CA Vivek</span>
          <h2 style={{ fontSize: '1.9rem', margin: '10px 0 16px' }}>
            Advice you can act on, from a CA who has seen it all
          </h2>
          <p className="muted">
            CA Vivek Reddy is a Chartered Accountant with 12+ years of experience across direct
            tax, GST, FEMA and business advisory — representing individuals, NRIs, startups and
            established companies.
          </p>
          <p className="muted" style={{ marginTop: 10 }}>
            The firm combines rigorous technical work with plain-language advice: you will always
            know what is happening, why it matters and what it costs.
          </p>
          <div style={{ marginTop: 22 }}>
            <a className="btn btn-navy" href="#about">
              More About Us
            </a>
          </div>
        </div>
        <div className="avatar">CA</div>
      </div>
    </Section>
  );
}
