import { ARTICLES } from '../../data/articles.js';
import { Section, SectionHeading } from '../ui/Section.jsx';

export function Insights() {
  return (
    <Section id="insights">
      <SectionHeading
        kicker="Latest Tax Insights"
        title="Educational articles from the desk of CA Vivek"
        text="Sample articles demonstrating expertise — replace with your published content."
        maxWidth={640}
      />
      <div className="grid grid-2" style={{ gridTemplateColumns: 'repeat(auto-fit,minmax(300px,1fr))' }}>
        {ARTICLES.map((article) => (
          <article className="article" key={article.t}>
            <div className="cover">{article.icon}</div>
            <div className="body">
              <span className="tag">{article.tag}</span>
              <h4>{article.t}</h4>
              <p>{article.p}</p>
            </div>
          </article>
        ))}
      </div>
    </Section>
  );
}
