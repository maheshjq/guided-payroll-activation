import { useEffect, useRef } from 'react';
import { useLocation } from 'react-router-dom';
import { pageTitle } from '../domain/titles';

/**
 * Sets the document title per route (DC-09) and, after in-app navigation, moves focus to
 * the main region so the new page is announced (DC-10). The first render keeps focus as is.
 */
export function RouteFocus({ mainId = 'main' }: { mainId?: string }) {
  const { pathname } = useLocation();
  const first = useRef(true);

  useEffect(() => {
    document.title = pageTitle(pathname);
    if (first.current) {
      first.current = false;
      return;
    }
    document.getElementById(mainId)?.focus();
  }, [pathname, mainId]);

  return null;
}
