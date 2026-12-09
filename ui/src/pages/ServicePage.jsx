import { PageHero } from '../components/ui/PageHero.jsx';
import { Checklist, Steps, Faq, NoteBox, Guide } from '../components/ui/Content.jsx';
import { SideCard, Chips, CtaBand } from '../components/ui/Panels.jsx';
import { itemSlug } from '../data/slug.js';

const RELATED = [
  ['Notices', '#notices'],
  ['Tax Compliance', '#compliance'],
  ['Tax Planning', '#planning'],
  ['NRI Services', '#nri'],
  ['Business Services', '#business'],
];

function ServiceGroups({ pageKey, groups }) {
  return groups.map((group) => (
    <div className="group-card" id={`${pageKey}-${group.slug}`} key={group.slug}>
      <header>
        <h3>{group.name}</h3>
      </header>
      <div className="items">
        {group.items.map((item) => (
          <div className="item" id={`${pageKey}-item-${itemSlug(item)}`} key={item.t}>
            <h4>{item.t}</h4>
            <p>{item.d}</p>
          </div>
        ))}
      </div>
    </div>
  ));
}

function ServiceGrid({ pageKey, items }) {
  return (
    <div className="item-grid">
      {items.map((item) => (
        <div className="mini" id={`${pageKey}-item-${itemSlug(item)}`} key={item.t}>
          <h4>{item.t}</h4>
          <p>{item.d}</p>
          {item.slug && (
            <a className="learn" href={`#${pageKey}/${item.slug}`}>
              Read the guidance
            </a>
          )}
        </div>
      ))}
    </div>
  );
}

/** Renders any practice area from `data/services`. */
export function ServicePage({ pageKey, data }) {
  return (
    <>
      <PageHero crumb={data.title} title={data.title} tag={data.tag} />

      <div className="container">
        <div className="page-grid">
          <div className="main-col">
            <h2>Who this service is for</h2>
            <Checklist items={data.who} />
            {data.note && <NoteBox>{data.note}</NoteBox>}

            <h2>What we handle</h2>
            {data.groups ? (
              <ServiceGroups pageKey={pageKey} groups={data.groups} />
            ) : (
              <ServiceGrid pageKey={pageKey} items={data.flat} />
            )}

            {data.guides && (
              <>
                <h2>Detailed guidance</h2>
                {Object.entries(data.guides).map(([slug, guide]) => (
                  <Guide id={`${pageKey}-${slug}`} guide={guide} key={slug} />
                ))}
              </>
            )}

            <h2>How the engagement works</h2>
            <Steps steps={data.process} />

            <h2>Frequently asked questions</h2>
            <Faq items={data.faqs} />
          </div>

          <aside className="side-col">
            <SideCard
              title={`Book a ${data.consult} Consultation`}
              text="Describe your case and get a clear action plan with indicative timelines and fees."
              action="Book Consultation"
              href={`#consult?type=${data.consultId}`}
            />
            <SideCard title="📋 Keep these handy" variant="light">
              <Checklist items={data.prepare} />
            </SideCard>
            <SideCard title="🔗 Related services" variant="light">
              <Chips links={RELATED} />
            </SideCard>
          </aside>
        </div>
      </div>

      <div className="container">
        <CtaBand
          title="Not sure where your matter fits?"
          text="Book a consultation — we'll listen, classify the issue correctly and point you to the right engagement."
        />
      </div>
    </>
  );
}
