import { Hero } from '../components/sections/Hero.jsx';
import { TrustStrip } from '../components/sections/TrustStrip.jsx';
import { Pathways } from '../components/sections/Pathways.jsx';
import { AboutTeaser } from '../components/sections/AboutTeaser.jsx';
import { Insights } from '../components/sections/Insights.jsx';
import { Section } from '../components/ui/Section.jsx';
import { CtaBand } from '../components/ui/Panels.jsx';

export function HomePage() {
  return (
    <>
      <Hero />
      <TrustStrip />
      <Pathways />
      <AboutTeaser />
      <Insights />
      <Section style={{ paddingTop: 0 }}>
        <CtaBand
          title="Describe your issue. We'll chart the path."
          text="Select the consultation type that best matches your case, share a few details, and we'll take it from there."
        />
      </Section>
    </>
  );
}
