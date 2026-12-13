import { HERO_BADGES } from '../../data/site.js';

export function Hero() {
  return (
    <section className="hero">
      <div className="container">
        <h1>
          Clarity in Tax. <span className="gold">Confidence</span> in Every Financial Decision.
        </h1>
        <p className="sub">
          FinTax Insights by CA Vivek helps individuals, families, NRIs, startups and established
          businesses with tax notices, compliance, planning and corporate services — with clear
          advice and dependable execution.
        </p>
        <div className="hero-actions">
          <a className="btn btn-gold btn-hero-cta" href="#consult">
            Book Consultation
          </a>
          <a className="btn btn-outline btn-hero-secondary" href="#notices">
            Explore Services
          </a>
        </div>
        <div className="hero-badges">
          {HERO_BADGES.map((badge) => (
            <span key={badge}>{badge}</span>
          ))}
        </div>
      </div>
    </section>
  );
}
