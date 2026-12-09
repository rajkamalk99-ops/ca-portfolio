export function CtaBand({ title, text, action = 'Book Consultation', href = '#consult' }) {
  return (
    <div className="cta-band">
      <h2>{title}</h2>
      <p>{text}</p>
      <a className="btn btn-gold" href={href}>
        {action}
      </a>
    </div>
  );
}

export function SideCard({ title, text, action, href, variant = 'dark', children }) {
  return (
    <div className={`side-card ${variant === 'light' ? 'light' : ''}`.trim()}>
      <h3>{title}</h3>
      {text && <p>{text}</p>}
      {children}
      {action && (
        <a className="btn btn-gold" href={href}>
          {action}
        </a>
      )}
    </div>
  );
}

export function Chips({ links }) {
  return (
    <div className="chips">
      {links.map(([label, href]) => (
        <a className="chip" href={href} key={href}>
          {label}
        </a>
      ))}
    </div>
  );
}
