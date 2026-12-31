import { expect, test } from '@playwright/test';
import { dobForAge, itemCard, lowRiskLead, registerAndSubmit, registerLead, state, upload, uploadSample } from './helpers';

test('AC-01 register a lead shows a case id and the SAVINGS checklist', async ({ page }) => {
  const caseId = await registerLead(page, lowRiskLead({ full_name: 'Asha Register Test' }));
  expect(caseId).toMatch(/^OBX-\d{6}$/);
  const checklist = page.getByTestId('checklist');
  await expect(checklist.getByRole('listitem')).toHaveCount(3);
  for (const item of ['ID_PROOF', 'ADDRESS_PROOF', 'PHOTOGRAPH']) {
    await expect(page.getByTestId(`checklist-item-${item}`)).toBeVisible();
  }
  await page.getByTestId('continue-to-documents').click();
  await expect(page.getByTestId('case-summary').getByTestId('case-id')).toHaveText(caseId);
  await expect(state(page)).toHaveText('Initiated');
});

test('AC-01 client-side validation blocks an invalid lead', async ({ page }) => {
  await page.goto('/apply');
  await page.getByLabel('Full name').fill('A');
  await page.getByLabel('Email').fill('not-an-email');
  await page.getByRole('button', { name: 'Register' }).click();
  await expect(page.getByTestId('error-full_name')).toHaveText('must be 2 to 100 characters');
  await expect(page.getByTestId('error-email')).toBeVisible();
  await expect(page.getByTestId('registration-success')).toHaveCount(0);
});

test('AC-02 submit is blocked until the checklist is complete', async ({ page }) => {
  await registerLead(page, lowRiskLead({ full_name: 'Bina Incomplete Test' }));
  await page.getByTestId('continue-to-documents').click();
  await upload(page, 'ID_PROOF', 'pan_card.pdf');
  await upload(page, 'ADDRESS_PROOF', 'utility_bill.pdf');
  await expect(page.getByTestId('checklist-progress')).toContainText('2 of 3 items ready');
  await page.getByTestId('submit-case').click();
  const missing = page.getByTestId('missing-items');
  await expect(missing).toContainText('PHOTOGRAPH');
  await expect(missing).not.toContainText('ID_PROOF');
  await expect(state(page)).toHaveText('Initiated');

  await upload(page, 'PHOTOGRAPH', 'photograph.jpg');
  await page.getByTestId('submit-case').click();
  await expect(state(page)).not.toHaveText('Initiated');
});

test('AC-03 an unrecognised upload is flagged with immediate feedback', async ({ page }) => {
  await registerLead(page, lowRiskLead({ full_name: 'Chitra Flag Test' }));
  await page.getByTestId('continue-to-documents').click();
  await uploadSample(page, 'ID_PROOF', 'holiday_photo.png');
  const card = itemCard(page, 'ID_PROOF');
  await expect(card.getByTestId('doc-type')).toHaveText('UNRECOGNISED');
  await expect(card.getByTestId('doc-confidence')).toHaveText('0%');
  await expect(card.getByTestId('flag-UNRECOGNISED_DOCUMENT')).toBeVisible();
  await expect(card.getByTestId('item-satisfied')).toHaveText('Needed');

  await uploadSample(page, 'ADDRESS_PROOF', 'blurry_aadhaar.jpg');
  const address = itemCard(page, 'ADDRESS_PROOF');
  await expect(address.getByTestId('doc-confidence')).toHaveText('62%');
  await expect(address.getByTestId('flag-AMBIGUOUS_CLASSIFICATION')).toBeVisible();

  await upload(page, 'PHOTOGRAPH', 'pan_card.pdf');
  await expect(itemCard(page, 'PHOTOGRAPH').getByTestId('flag-DOCUMENT_TYPE_MISMATCH')).toBeVisible();

  await uploadSample(page, 'ID_PROOF', 'pan_card.pdf');
  await expect(card.getByTestId('doc-confidence')).toHaveText('98%');
  await expect(card.getByTestId('doc-flags')).toHaveCount(0);
});

test('AC-05 a watchlist name ends in manual review with the AML reason', async ({ page }) => {
  await registerAndSubmit(page, lowRiskLead({ full_name: 'Viktor Andrel Kasimov' }));
  await expect(state(page)).toHaveText('Manual review');
  const decision = page.getByTestId('decision');
  await expect(decision.locator('[data-code="AML_WATCHLIST_HIT"]')).toBeVisible();
  await expect(page.getByTestId('account-number')).toHaveText('Not yet');
});

test('AC-06 the risk band and score are shown to the prospect', async ({ page }) => {
  await registerAndSubmit(
    page,
    lowRiskLead({
      full_name: 'Dev Medium Band Test',
      date_of_birth: dobForAge(22),
      income_band: 'BELOW_3L',
      occupation_category: 'SELF_EMPLOYED',
      geography: 'DOMESTIC_NON_METRO',
    }),
  );
  await expect(page.getByTestId('risk-band')).toHaveText('MEDIUM');
  await expect(page.getByTestId('risk-score')).toContainText('score 55, RISK-v1');
  await expect(state(page)).toHaveText('Manual review');
  await expect(page.getByTestId('decision').locator('[data-code="RISK_BAND_MEDIUM"]')).toBeVisible();
});
