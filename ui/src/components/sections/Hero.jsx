import { HERO_BADGES } from '../../data/site.js';

export function Hero() {
  return (
    <section className="hero">
      <div className="container">
        <h1>
          Clarity in Tax. <span className="gold">Confidence</span> in Every Financial Decision.
        </h1>
        <p className="sub">
          FinTax Insights by CA Vivek provides comprehensive tax, financial and corporate advisory
          services to individuals, families, NRIs, startups and established businesses. From tax
          notice representation and regulatory compliance to strategic tax planning and corporate
          services, we deliver tailored solutions backed by professional expertise, clarity and
          dependable execution.
        </p>
        <div className="hero-actions">
          <a className="btn btn-gold btn-hero-cta" href="#consult">
            Book Consultation
          </a>
          <a className="btn btn-outline btn-hero-secondary" href="#notices">
            Explore Services
          </a>
        </div>
        <ul className="hero-badges">
          {HERO_BADGES.map((badge) => (
            <li key={badge}>{badge}</li>
          ))}
        </ul>
      </div>
    </section>
  );
}
