export function Section({ id, className = '', style, children }) {
  return (
    <section id={id} className={`section ${className}`.trim()} style={style}>
      <div className="container">{children}</div>
    </section>
  );
}

export function SectionHeading({ kicker, title, text, maxWidth = 680 }) {
  return (
    <div className="center" style={{ maxWidth, margin: '0 auto 40px' }}>
      {kicker && <span className="kicker">{kicker}</span>}
      <h2 style={{ fontSize: '2rem', margin: '10px 0' }}>{title}</h2>
      {text && <p className="muted">{text}</p>}
    </div>
  );
}
