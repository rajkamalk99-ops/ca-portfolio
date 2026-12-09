import { useCallback, useEffect, useState } from 'react';

/**
 * Hash router: `#page`, `#page/anchor` and `#page?query=value`.
 * Kept hash-based so every existing link keeps working and FastAPI needs no
 * catch-all route.
 */
export function parseHash(hash = window.location.hash) {
  const raw = (hash || '#home').slice(1);
  const [path, query = ''] = raw.split('?');
  const [page, anchor = ''] = path.split('/');
  return { page: page || 'home', anchor, query };
}

export function useHashRoute() {
  const [route, setRoute] = useState(() => parseHash());

  useEffect(() => {
    const onChange = () => setRoute(parseHash());
    window.addEventListener('hashchange', onChange);
    return () => window.removeEventListener('hashchange', onChange);
  }, []);

  const navigate = useCallback((to) => {
    window.location.hash = to.startsWith('#') ? to.slice(1) : to;
  }, []);

  return { ...route, navigate };
}
