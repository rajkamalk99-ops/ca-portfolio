export function Checklist({ items }) {
  return (
    <ul className="checklist">
      {items.map((item) => (
        <li key={item}>{item}</li>
      ))}
    </ul>
  );
}

export function Steps({ steps }) {
  return (
    <ol className="steps">
      {steps.map(([title, text]) => (
        <li key={title}>
          <strong>{title}</strong>
          <span>{text}</span>
        </li>
      ))}
    </ol>
  );
}

export function Faq({ items }) {
  return (
    <div className="faq">
      {items.map(([question, answer]) => (
        <details key={question}>
          <summary>{question}</summary>
          <p>{answer}</p>
        </details>
      ))}
    </div>
  );
}

export function NoteBox({ children }) {
  return <div className="note-box">ℹ️ {children}</div>;
}

export function Guide({ id, guide }) {
  return (
    <article className="guide" id={id}>
      <header>
        <h3>{guide.title}</h3>
        <p>{guide.intro}</p>
      </header>
      {guide.sections.map((section) => (
        <div className="guide-section" key={section.h}>
          <h4>{section.h}</h4>
          <ul>
            {section.items.map((item) => (
              <li key={item}>{item}</li>
            ))}
          </ul>
        </div>
      ))}
      <div className="guide-foot">
        <div>
          <h4>📋 Keep these handy</h4>
          <Checklist items={guide.checklist} />
        </div>
        <div>
          <h4>Frequently asked</h4>
          <Faq items={guide.faqs} />
        </div>
      </div>
    </article>
  );
}
