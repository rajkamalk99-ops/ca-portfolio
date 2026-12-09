import { HERO_BADGES } from '../../data/site.js';

export function Hero() {
  return (
    <section className="hero">
      <div className="container">
        <span className="kicker">Chartered Accountant · Tax · GST · FEMA · Advisory</span>
        <h1 style={{ marginTop: 14 }}>
          Clarity in tax. <span className="gold">Confidence</span> in every financial decision.
        </h1>
        <p className="sub">
          FinTax Insights by CA Vivek helps individuals, families, NRIs, startups and established
          businesses with tax notices, compliance, planning and corporate services — with clear
          advice and dependable execution.
        </p>
        <a className="btn btn-gold" href="#consult">
          Book Consultation
        </a>
        &nbsp;&nbsp;
        <a
          className="btn btn-outline"
          href="#notices"
          style={{ borderColor: 'rgba(255,255,255,.6)', color: '#fff', background: 'transparent' }}
        >
          Explore Services
        </a>
        <div className="hero-badges">
          {HERO_BADGES.map((badge) => (
            <span key={badge}>{badge}</span>
          ))}
        </div>
      </div>
    </section>
  );
}
