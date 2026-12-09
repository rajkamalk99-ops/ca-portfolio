import { useEffect } from 'react';
import { useHashRoute } from './hooks/useHashRoute.js';
import { SiteLayout } from './components/layout/SiteLayout.jsx';
import { HomePage } from './pages/HomePage.jsx';
import { AboutPage } from './pages/AboutPage.jsx';
import { ConsultPage } from './pages/ConsultPage.jsx';
import { ServicePage } from './pages/ServicePage.jsx';
import { SERVICES } from './data/services/index.js';

const PAGES = {
  home: HomePage,
  about: AboutPage,
  consult: ConsultPage,
  ...Object.fromEntries(
    Object.entries(SERVICES).map(([key, data]) => [key, () => <ServicePage pageKey={key} data={data} />]),
  ),
};

export function App() {
  const { page, anchor, query } = useHashRoute();
  const Page = PAGES[page] || HomePage;

  useEffect(() => {
    if (anchor) {
      const el = document.getElementById(`${page}-${anchor}`);
      if (el) {
        const timer = setTimeout(() => el.scrollIntoView({ behavior: 'smooth', block: 'start' }), 60);
        return () => clearTimeout(timer);
      }
    }
    window.scrollTo({ top: 0 });
  }, [page, anchor]);

  const preselect = new URLSearchParams(query).get('type');

  return (
    <SiteLayout activePage={page}>
      {page === 'consult' ? <ConsultPage preselect={preselect} /> : <Page />}
    </SiteLayout>
  );
}
