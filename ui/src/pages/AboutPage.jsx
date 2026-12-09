import { PageHero } from '../components/ui/PageHero.jsx';
import { Checklist } from '../components/ui/Content.jsx';
import { SideCard } from '../components/ui/Panels.jsx';
import { SITE } from '../data/site.js';

const EXPERTISE = [
  'Direct tax — assessments, scrutiny, appeals and planning',
  'GST & indirect tax — compliance, advisory and litigation support',
  'FEMA & NRI taxation — cross-border transactions and repatriation',
  'Business advisory — setup, accounting, audit, ROC and virtual CFO',
  '[Add degrees, certifications and memberships — e.g., DISA, FAFD, IFRS]',
];

export function AboutPage() {
  return (
    <>
      <PageHero
        crumb="About Us"
        title="About FinTax Insights by CA Vivek"
        tag="A boutique tax and advisory firm built on one principle: clients deserve advice they can actually understand and act on."
      />

      <div className="container">
        <div className="page-grid">
          <div className="main-col">
            <h2>The firm</h2>
            <p>
              FinTax Insights is a full-service tax and business advisory practice founded and led by{' '}
              <strong>CA Vivek Reddy</strong>. The firm serves individuals, families, NRIs, startups
              and established businesses across India and abroad.
            </p>
            <p>
              Every engagement — from a single ITR filing to a complex departmental dispute —
              receives the same discipline: understand completely, document rigorously, and
              communicate plainly.
            </p>

            <h2>Professional expertise &amp; experience</h2>
            <Checklist items={EXPERTISE} />

            <h2>Where we work</h2>
            <p>
              The practice is available across all metropolitan cities in India, and digitally
              available all over the world — so your location never gets in the way of good advice.
            </p>
            <Checklist items={SITE.reach} />
          </div>

          <aside className="side-col">
            <SideCard
              title="📅 Book a consultation"
              text="In-person or virtual — the first step to getting your matter sorted."
              action="Book Consultation"
              href="#consult"
            />
            <SideCard title="📋 Contact information" variant="light">
              <ul className="fact-list">
                <li>
                  <strong>Phone</strong>
                  <span>{SITE.phone}</span>
                </li>
                <li>
                  <strong>Email</strong>
                  <span>{SITE.email}</span>
                </li>
                <li>
                  <strong>Availability</strong>
                  <span>24×7 — enquiries and document sharing</span>
                </li>
                <li>
                  <strong>Virtual</strong>
                  <span>Video consults across time zones</span>
                </li>
              </ul>
            </SideCard>
            <SideCard title="📍 Where we work" variant="light">
              <div id="locations">
                <Checklist items={SITE.reach} />
              </div>
            </SideCard>
          </aside>
        </div>
      </div>
    </>
  );
}
