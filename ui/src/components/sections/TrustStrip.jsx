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
      </div>
    </div>
  );
}
