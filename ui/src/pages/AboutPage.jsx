import { PageHero } from '../components/ui/PageHero.jsx';
import { Checklist } from '../components/ui/Content.jsx';
import { SideCard } from '../components/ui/Panels.jsx';
import { SITE } from '../data/site.js';

const EXPERTISE = [
  'Income Tax',
  'GST',
  'Financial & Tax Planning',
  'Property & Capital Gains Advisory',
  'NRI Taxation & Advisory',
  'Business & Corporate Advisory',
  'Accounting, Audit & Compliance',
  'Investment & Wealth Planning',
];

const CITIES = [
  'Hyderabad',
  'Bangalore',
  'Mumbai',
  'Delhi',
  'Noida',
  'Gurgaon',
  'Kolkata',
];

export function AboutPage() {
  return (
    <>
      <PageHero
        crumb="About Us"
        title="About FinTax Insights by CA Vivek"
        tag="A professional tax, financial and advisory services platform backed by a dedicated team of Qualified Chartered Accountants."
      />

      <div className="container">
        <div className="page-grid">
          <div className="main-col">
            <p>
              FinTax Insights by CA Vivek is a professional tax, financial and advisory services
              platform backed by a dedicated team of Qualified Chartered Accountants, headed by{' '}
              <strong>CA Vivek Reddy</strong>.
            </p>
            <p>
              With over 15 years of professional experience, we are committed to delivering
              comprehensive, reliable and practical financial and tax solutions to individuals,
              families, professionals, entrepreneurs and businesses.
            </p>
            <p>
              Having served 5,000+ clients across India and overseas, we combine professional
              expertise with a technology-driven approach to make quality financial and tax advisory
              services accessible to clients across geographical boundaries.
            </p>
            <p>
              With a pan-India virtual presence and service capabilities across major metropolitan
              cities, including {CITIES.slice(0, -1).join(', ')} and {CITIES[CITIES.length - 1]}, we
              serve clients throughout India and internationally, including Non-Resident Indians
              (NRIs) seeking professional assistance with their Indian tax and financial matters.
            </p>

            <h2>Our areas of expertise</h2>
            <Checklist items={EXPERTISE} />

            <h2>Our vision — introducing Your Family CA</h2>
            <p>
              As part of our vision to make professional financial guidance accessible to every
              family, FinTax Insights by CA Vivek is building <strong>Your Family CA</strong>, a
              dedicated family-centric financial advisory platform.
            </p>
            <p>
              We believe that financial planning should go beyond individuals and address the
              financial needs of the entire family. Income, investments, taxation, properties,
              savings, liabilities, wealth creation and succession planning are all interconnected
              aspects of a family&rsquo;s financial journey.
            </p>
            <p>
              Your Family CA aims to bring all these aspects together by providing families with
              dedicated Chartered Accountant support and coordinated financial guidance under one
              platform.
            </p>
            <p>
              Our vision is to establish a trusted Chartered Accountant as an integral part of every
              family&rsquo;s financial journey, helping them organise, manage, protect and grow their
              wealth across generations.
            </p>

            <h2>Where we work</h2>
            <p>
              A pan-India virtual presence with service capabilities across major metropolitan
              cities — so your location never gets in the way of good advice.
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
