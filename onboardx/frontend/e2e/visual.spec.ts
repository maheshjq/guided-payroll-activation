import { expect, test } from '@playwright/test';
import { lowRiskLead, masks, registerAndSubmit, staffLogin, staffPage } from './helpers';

// Fixed, illustrative report figures so the reports snapshot does not depend on test order.
const REPORT_FIXTURE = {
  tat_by_product: {
    SAVINGS: { decided_cases: 4, avg_seconds: 1800 },
    CURRENT: { decided_cases: 1, avg_seconds: 3600 },
    NRE: { decided_cases: 0, avg_seconds: null },
  },
  funnel: { INITIATED: 10, DOCS_SUBMITTED: 8, SCREENED: 8, CLASSIFIED: 8, MANUAL_REVIEW: 3, APPROVED: 4, REJECTED: 1 },
  manual_review_backlog: { count: 3, oldest_age_seconds: 5400 },
  avg_time_per_stage: [
    { from: 'INITIATED', to: 'DOCS_SUBMITTED', count: 8, avg_seconds: 900 },
    { from: 'CLASSIFIED', to: 'APPROVED', count: 4, avg_seconds: 600 },
  ],
  top_rejection_reasons: [
    { reason_code: 'DOC_ILLEGIBLE', count: 3 },
    { reason_code: 'POLICY_DECLINE', count: 1 },
  ],
  dropped_leads: 2,
};

test('visual: landing page', async ({ page }) => {
  await page.goto('/');
  await expect(page.getByTestId('landing')).toBeVisible();
  await expect(page).toHaveScreenshot('landing.png', { fullPage: true });
});

test('AC-01 visual: register form with validation errors', async ({ page }) => {
  await page.goto('/apply');
  await page.getByRole('button', { name: 'Register' }).click();
  await expect(page.getByTestId('error-full_name')).toBeVisible();
  await expect(page).toHaveScreenshot('register-form.png', { fullPage: true });
});

test('AC-07 visual: analyst workbench case review', async ({ page, browser }) => {
  const caseId = await registerAndSubmit(page, lowRiskLead({ full_name: 'Gita Snapshot Test' }));
  const analyst = await staffPage(browser, 'analyst');
  await analyst.goto(`/analyst/cases/${caseId}`);
  await expect(analyst.getByTestId('review-PHOTOGRAPH').getByTestId('verify')).toBeVisible();
  await expect(analyst).toHaveScreenshot('analyst-workbench-case.png', { fullPage: true, mask: masks(analyst) });
  await analyst.context().close();
});

test('AC-10 visual: reports dashboard', async ({ page }) => {
  await page.route('**/api/reports/summary', (route) => route.fulfill({ json: REPORT_FIXTURE }));
  await staffLogin(page, 'admin');
  await page.getByRole('link', { name: 'Reports' }).click();
  await expect(page.getByTestId('backlog-count')).toHaveText('3');
  await expect(page).toHaveScreenshot('reports.png', { fullPage: true });
});

test.describe('mobile', () => {
  test.use({ viewport: { width: 375, height: 740 }, deviceScaleFactor: 1, isMobile: false, hasTouch: true });

  test('mobile layout stacks navigation and form fields', async ({ page }) => {
    await page.goto('/');
    const links = page.getByRole('navigation', { name: 'Main' }).getByRole('link');
    await expect(links).toHaveCount(2);
    const first = await links.nth(0).boundingBox();
    const second = await links.nth(1).boundingBox();
    expect(first && second && second.y > first.y).toBeTruthy();
    expect(first && first.width > 300).toBeTruthy();
    await expect(page).toHaveScreenshot('mobile-landing.png', { fullPage: true });

    await page.getByTestId('apply-link').click();
    const name = await page.getByLabel('Full name').boundingBox();
    const email = await page.getByLabel('Email').boundingBox();
    expect(name && email && email.y > name.y && Math.abs(email.x - name.x) < 2).toBeTruthy();
    const width = await page.evaluate(() => document.documentElement.scrollWidth);
    expect(width).toBeLessThanOrEqual(375);
    await expect(page).toHaveScreenshot('mobile-register.png', { fullPage: true });
  });
});
