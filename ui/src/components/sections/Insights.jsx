import { useState } from 'react';
import { ARTICLES } from '../../data/articles.js';
import { Section, SectionHeading } from '../ui/Section.jsx';

function CaseCard({ article, index }) {
  const [open, setOpen] = useState(false);
  const panelId = `case-${index}-detail`;

  return (
    <article className={`article ${open ? 'open' : ''}`.trim()}>
      <div
        className="article-toggle"
        role="button"
        tabIndex={0}
        aria-expanded={open}
        aria-controls={panelId}
        onClick={() => setOpen((value) => !value)}
        onKeyDown={(event) => {
          if (event.key === 'Enter' || event.key === ' ') {
            event.preventDefault();
            setOpen((value) => !value);
          }
        }}
      >
        <div className="cover">{article.icon}</div>
        <div className="body">
          <span className="tag">{article.tag}</span>
          <h4>{article.t}</h4>
          <p>{article.p}</p>
          <span className="article-more">
            {open ? 'Hide details' : 'How we handled it'}
            <span className="chev" aria-hidden="true">
              ▾
            </span>
          </span>
        </div>
      </div>
      <div className="article-how" id={panelId} hidden={!open}>
        <strong>How we handled it:</strong> {article.how}
      </div>
    </article>
  );
}

export function Insights() {
  return (
    <Section id="insights">
      <SectionHeading
        kicker="Case Studies"
        title="How the team has handled real matters"
        text="A closer look at recent engagements — the problem, the approach and the outcome. Select a card to see how we handled it."
        maxWidth={640}
      />
      <div className="grid grid-2 case-grid">
        {ARTICLES.map((article, index) => (
          <CaseCard article={article} index={index} key={article.t} />
        ))}
      </div>
    </Section>
  );
}
