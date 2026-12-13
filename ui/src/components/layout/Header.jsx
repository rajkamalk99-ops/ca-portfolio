import { useEffect, useRef, useState } from 'react';
import { NAV } from '../../data/navigation.js';
import { SITE } from '../../data/site.js';

function isActive(item, activePage) {
  return item.id === activePage || (item.match || []).includes(activePage);
}

function NavItem({ item, activePage, align }) {
  const [open, setOpen] = useState(false);
  const ref = useRef(null);

  useEffect(() => {
    if (!open) return undefined;
    const onPointerDown = (event) => {
      if (ref.current && !ref.current.contains(event.target)) setOpen(false);
    };
    const onKeyDown = (event) => {
      if (event.key === 'Escape') setOpen(false);
    };
    document.addEventListener('pointerdown', onPointerDown);
    document.addEventListener('keydown', onKeyDown);
    return () => {
      document.removeEventListener('pointerdown', onPointerDown);
      document.removeEventListener('keydown', onKeyDown);
    };
  }, [open]);

  const hasChildren = Boolean(item.children?.length);

  return (
    <div
      ref={ref}
      className={`nav-item ${isActive(item, activePage) ? 'active' : ''} ${open ? 'open' : ''} ${align === 'right' ? 'align-right' : ''}`.trim()}
      data-id={item.id}
      onMouseLeave={() => setOpen(false)}
    >
      <a
        className="nav-link"
        href={`#${item.id}`}
        aria-haspopup={hasChildren ? 'true' : undefined}
        aria-expanded={hasChildren ? open : undefined}
        onClick={() => {
          if (hasChildren) setOpen((value) => !value);
        }}
      >
        {item.label}
        {hasChildren && <span className="caret"> ▾</span>}
      </a>
      {hasChildren && (
        <div className="dropdown">
          {item.children.map((child) =>
            child.heading ? (
              <span className="dropdown-heading" key={child.heading}>
                {child.heading}
              </span>
            ) : (
              <a href={`#${child.href}`} key={child.href + child.label} onClick={() => setOpen(false)}>
                {child.label}
              </a>
            ),
          )}
        </div>
      )}
    </div>
  );
}

export function Header({ activePage }) {
  const [menuOpen, setMenuOpen] = useState(false);
  // The right-most dropdown is anchored to its right edge so it cannot spill
  // outside the container.
  const lastWithChildren = NAV.reduce((last, item, index) => (item.children?.length ? index : last), -1);

  return (
    <>
      <div className="top-strip">
        <div className="container">
          <span>📞 {SITE.phone}</span>
          <span>✉ {SITE.email}</span>
        </div>
      </div>

      <header className="site-header">
        <div className="container navwrap">
          <a className="brand" href="#home">
            <img className="brand-logo" src={SITE.logo} alt={`${SITE.name} ${SITE.tagline}`} />
            <span className="brand-text">
              {SITE.name}
              <small>{SITE.tagline}</small>
            </span>
          </a>

          <nav className="main-nav">
            {NAV.map((item, index) => (
              <NavItem
                key={item.id}
                item={item}
                activePage={activePage}
                align={index === lastWithChildren ? 'right' : 'left'}
              />
            ))}
          </nav>

          <button
            className="burger"
            aria-label="Open menu"
            aria-expanded={menuOpen}
            onClick={() => setMenuOpen((open) => !open)}
          >
            ☰
          </button>
        </div>

        <div className={`mobile-panel ${menuOpen ? 'open' : ''}`.trim()}>
          {NAV.map((item) =>
            item.children ? (
              <details key={item.id}>
                <summary>{item.label} ▾</summary>
                {item.children.map((child) =>
                  child.heading ? (
                    <span className="mobile-heading" key={child.heading}>
                      {child.heading}
                    </span>
                  ) : (
                    <a href={`#${child.href}`} key={child.href + child.label} onClick={() => setMenuOpen(false)}>
                      {child.label}
                    </a>
                  ),
                )}
              </details>
            ) : (
              <a href={`#${item.id}`} key={item.id} onClick={() => setMenuOpen(false)}>
                {item.label}
              </a>
            ),
          )}
        </div>
      </header>
    </>
  );
}
