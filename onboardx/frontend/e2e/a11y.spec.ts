import { expect, test } from '@playwright/test';
import { staffLogin } from './helpers';

test.describe('narrow screens', () => {
  test.use({ viewport: { width: 320, height: 740 }, deviceScaleFactor: 1, isMobile: false, hasTouch: true });

  test('AC-10 admin console and reports reflow without sideways scrolling at 320px', async ({ page }) => {
    await staffLogin(page, 'admin');
    await expect(page.getByTestId('users-table')).toBeVisible();
    expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(320);
    await page.getByRole('link', { name: 'Reports' }).click();
    await expect(page.getByTestId('report-funnel')).toBeVisible();
    expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(320);
  });
});

test('AC-10 navigation sets the page title and moves focus to the main region', async ({ page }) => {
  await staffLogin(page, 'admin');
  await expect(page).toHaveTitle('Admin console - OnboardX');
  await page.getByRole('link', { name: 'Reports' }).click();
  await expect(page).toHaveTitle('Reports - OnboardX');
  await expect(page.locator('main')).toBeFocused();
});

test('AC-01 the keyboard focus ring uses the high-contrast colour', async ({ page }) => {
  await page.goto('/apply');
  await page.getByLabel('Full name').focus();
  await page.keyboard.press('Tab');
  const outline = await page.getByLabel('Email').evaluate((el) => getComputedStyle(el).outlineColor);
  expect(outline).toBe('rgb(11, 92, 173)');
});
