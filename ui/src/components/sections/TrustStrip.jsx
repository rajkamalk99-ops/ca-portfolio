import { TRUST_STATS } from '../../data/site.js';

export function TrustStrip() {
  return (
    <div className="trust">
      <div className="container">
        <div className="trust-grid">
          {TRUST_STATS.map((stat) => (
            <div className="trust-card" key={stat.label}>
              <div className="num">
                {stat.value}
                <em>{stat.suffix}</em>
              </div>
              <p>{stat.label}</p>
            </div>
          ))}
        </div>
        <p className="small muted center" style={{ paddingBottom: 14 }}>
          * Sample figures shown for layout — replace with verified numbers and ratings compliant
          with professional rules.
        </p>
      </div>
    </div>
  );
}
