import { Header } from './Header.jsx';
import { Footer } from './Footer.jsx';
import { BottomBar } from './BottomBar.jsx';

export function SiteLayout({ activePage, children }) {
  return (
    <>
      <Header activePage={activePage} />
      <main>{children}</main>
      <Footer />
      <BottomBar />
    </>
  );
}
