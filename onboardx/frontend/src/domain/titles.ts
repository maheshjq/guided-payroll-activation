const TITLES: [RegExp, string][] = [
  [/^\/$/, 'Home'],
  [/^\/apply$/, 'Apply for an account'],
  [/^\/login$/, 'Staff login'],
  [/^\/case$/, 'My application'],
  [/^\/analyst$/, 'KYC analyst workbench'],
  [/^\/analyst\/cases\/[^/]+$/, 'Analyst case review'],
  [/^\/compliance$/, 'Compliance queue'],
  [/^\/compliance\/cases\/[^/]+$/, 'Compliance case'],
  [/^\/admin$/, 'Admin console'],
  [/^\/reports$/, 'Reports'],
];

/** Document title for a route (WCAG 2.4.2), for example "Reports - OnboardX". */
export function pageTitle(pathname: string): string {
  const path = pathname.length > 1 ? pathname.replace(/\/+$/, '') : pathname;
  const match = TITLES.find(([pattern]) => pattern.test(path));
  return `${match ? match[1] : 'Page not found'} - OnboardX`;
}
