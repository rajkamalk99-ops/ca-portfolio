import { PATHWAYS } from '../../data/site.js';
import { Section, SectionHeading } from '../ui/Section.jsx';

export function Pathways() {
  return (
    <Section>
      <SectionHeading
        kicker="Service Pathways"
        title="One entity for your entire tax journey"
        text="Choose the pathway that matches your situation — every path leads to the right consultation."
      />
      <div className="grid grid-3">
        {PATHWAYS.map((pathway) => (
          <div className="card pathway" key={pathway.title}>
            <div className="icon">{pathway.icon}</div>
            <h3>{pathway.title}</h3>
            <p className="muted">{pathway.text}</p>
            <a className="learn" href={pathway.to}>
              View services
            </a>
          </div>
        ))}
        <div className="card pathway" style={{ background: 'var(--navy)', borderColor: 'var(--navy)' }}>
          <div className="icon">📅</div>
          <h3 style={{ color: '#fff' }}>Not sure where to start?</h3>
          <p style={{ color: '#cfdcee' }}>
            Book a consultation and we&apos;ll classify your matter and guide you to the right
            service.
          </p>
          <a className="learn" href="#consult">
            Book now
          </a>
        </div>
      </div>
    </Section>
  );
}
