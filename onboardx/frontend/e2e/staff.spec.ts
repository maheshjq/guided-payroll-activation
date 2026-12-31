import { expect, test } from '@playwright/test';
import { itemCard, lowRiskLead, registerAndSubmit, state, staffLogin, staffPage, upload } from './helpers';

test('AC-07 a low-risk case is approved after the analyst verifies every document', async ({ page, browser }) => {
  const caseId = await registerAndSubmit(page, lowRiskLead({ full_name: 'Esha Approve Test' }));
  await expect(state(page)).toHaveText('Classified');
  await expect(page.getByTestId('risk-band')).toHaveText('LOW');

  const analyst = await staffPage(browser, 'analyst');
  await expect(analyst.getByTestId(`analyst-row-${caseId}`)).toBeVisible();
  await analyst.getByTestId(`analyst-row-${caseId}`).getByRole('link').click();
  for (const item of ['ID_PROOF', 'ADDRESS_PROOF', 'PHOTOGRAPH']) {
    const card = analyst.getByTestId(`review-${item}`);
    await card.getByTestId('verify').click();
    await expect(card.getByTestId('doc-status')).toHaveText('VERIFIED');
  }
  await expect(state(analyst)).toHaveText('Approved');
  await expect(analyst.getByTestId('account-number')).toHaveText(/^OBXA\d{10}$/);
  await analyst.context().close();

  await page.getByRole('button', { name: 'Refresh' }).click();
  await expect(state(page)).toHaveText('Approved');
  await expect(page.getByTestId('account-number')).toHaveText(/^OBXA\d{10}$/);
  await expect(page.getByTestId('notifications')).toContainText('APPROVED');
});

test('AC-08 a compliance override approves the case and the audit shows in the timeline', async ({ page, browser }) => {
  const caseId = await registerAndSubmit(page, lowRiskLead({ full_name: 'Amara Okonjo Bell' }));
  await expect(state(page)).toHaveText('Manual review');

  const officer = await staffPage(browser, 'compliance');
  const row = officer.getByTestId(`queue-row-${caseId}`);
  await expect(row.locator('[data-code="PEP_MATCH"]')).toBeVisible();
  await row.getByRole('link').click();
  await expect(officer.getByTestId('screening-hits')).toContainText('WL-0005');

  await officer.getByLabel('Reason code').first().selectOption('CLEARED_FALSE_POSITIVE');
  await officer.getByLabel('Comment').first().fill('short');
  await officer.getByTestId('submit-override').click();
  await expect(officer.getByTestId('comment-help')).toHaveText('Comment must be 10 to 500 characters');

  await officer.getByLabel('Comment').first().fill('Synthetic test: different date of birth from the PEP entry.');
  await officer.getByTestId('submit-override').click();
  await expect(state(officer)).toHaveText('Approved');
  await expect(officer.getByTestId('override-record')).toContainText('CLEARED_FALSE_POSITIVE');
  await expect(officer.getByTestId('override-record')).toContainText('by compliance');
  const overrideEvent = officer.locator('[data-testid="timeline-event"][data-event="OVERRIDE"]');
  await expect(overrideEvent).toContainText('compliance');
  await expect(overrideEvent).toContainText('CLEARED_FALSE_POSITIVE');
  await expect(officer.getByTestId('account-number')).toHaveText(/^OBXA\d{10}$/);
  await officer.context().close();

  await page.getByRole('button', { name: 'Refresh' }).click();
  await expect(page.locator('[data-testid="timeline-event"][data-event="OVERRIDE"]')).toBeVisible();
});

test('AC-09 a rejected document is re-uploaded without restarting the case', async ({ page, browser }) => {
  const caseId = await registerAndSubmit(page, lowRiskLead({ full_name: 'Farah Reupload Test' }));
  await expect(state(page)).toHaveText('Classified');

  const analyst = await staffPage(browser, 'analyst');
  await analyst.goto(`/analyst/cases/${caseId}`);
  const address = analyst.getByTestId('review-ADDRESS_PROOF');
  await address.getByTestId('reject-reason').selectOption('DOC_ILLEGIBLE');
  await address.getByTestId('reject').click();
  await expect(address.getByTestId('doc-status')).toHaveText('REJECTED');

  await page.getByRole('button', { name: 'Refresh' }).click();
  const card = itemCard(page, 'ADDRESS_PROOF');
  await expect(card.getByTestId('reupload-prompt')).toBeVisible();
  await expect(card.getByTestId('doc-rejection')).toContainText('Document illegible');
  await expect(page.getByTestId('notifications')).toContainText('DOCUMENT_REJECTED');

  await upload(page, 'ADDRESS_PROOF', 'utility_bill.pdf');
  await expect(card.getByTestId('doc-status')).toHaveText('UPLOADED');
  await expect(page.getByTestId('case-summary').getByTestId('case-id')).toHaveText(caseId);
  await expect(state(page)).toHaveText('Classified');

  await analyst.reload();
  for (const item of ['ID_PROOF', 'ADDRESS_PROOF', 'PHOTOGRAPH']) {
    const review = analyst.getByTestId(`review-${item}`);
    if (await review.getByTestId('verify').count()) await review.getByTestId('verify').click();
    await expect(review.getByTestId('doc-status')).toHaveText('VERIFIED');
  }
  await expect(state(analyst)).toHaveText('Approved');
  await analyst.context().close();
});

test('AC-10 admin reports and console are visible', async ({ page }) => {
  await staffLogin(page, 'admin');
  await expect(page).toHaveURL(/\/admin$/);
  await expect(page.getByTestId('admin-checklists')).toContainText('SAVINGS');
  await expect(page.getByTestId('admin-rules')).toContainText('RISK-v1');
  await expect(page.getByTestId('watchlist-table')).toContainText('Viktor Andrel Kasimov');
  await expect(page.getByTestId('users-table')).toContainText('analyst');

  await page.getByRole('link', { name: 'Reports' }).click();
  await expect(page.getByTestId('report-funnel')).toBeVisible();
  await expect(page.getByTestId('funnel-INITIATED')).toBeVisible();
  await expect(page.getByTestId('report-tat')).toContainText('SAVINGS');
  await expect(page.getByTestId('report-stages')).toBeVisible();
  await expect(page.getByTestId('report-reasons')).toContainText('Applicant under 18');
  await expect(page.getByTestId('report-dropped')).toBeVisible();
  const backlog = Number(await page.getByTestId('backlog-count').textContent());
  expect(backlog).toBeGreaterThanOrEqual(1);
});

test('AC-06.5 admin edits a draft rule as integers, publishes it, and it becomes read-only', async ({ page }) => {
  await staffLogin(page, 'admin');
  const name = `RISK-e2e-${Date.now()}`;
  await page.getByLabel('New draft name').fill(name);
  await page.getByRole('button', { name: 'Create draft from active version' }).click();
  const editor = page.locator('[data-testid^="rule-editor-"]').last();
  await expect(editor).toBeVisible();
  await editor.getByLabel('LOW up to (low_max)').fill('3.5');
  await editor.getByRole('button', { name: 'Save draft' }).click();
  await expect(editor.getByRole('alert')).toContainText('whole numbers');
  await editor.getByLabel('LOW up to (low_max)').fill('30');
  await editor.getByRole('button', { name: 'Save draft' }).click();
  await editor.getByRole('button', { name: 'Publish' }).click();
  await expect(page.locator('[data-testid^="rule-editor-"]')).toHaveCount(0);
  await expect(page.getByTestId('admin-rules')).toContainText(name);
});

test('NFR-04 role boundary: an analyst cannot open the compliance page', async ({ page }) => {
  await staffLogin(page, 'analyst');
  await expect(page.getByRole('link', { name: 'Compliance queue' })).toHaveCount(0);
  await expect(page.getByRole('link', { name: 'Reports' })).toHaveCount(0);
  await page.goto('/compliance');
  await expect(page.getByTestId('forbidden')).toBeVisible();
  await expect(page.getByTestId('compliance-queue')).toHaveCount(0);
  await page.goto('/reports');
  await expect(page.getByTestId('forbidden')).toBeVisible();
  await page.getByRole('button', { name: 'Log out' }).click();
  await page.goto('/analyst');
  await expect(page).toHaveURL(/\/login$/);
});
