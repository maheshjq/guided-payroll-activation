import { expect, test, type Locator } from '@playwright/test';
import { lowRiskLead, registerAndSubmit, state, staffPage } from './helpers';

const ALLOWED_PREFIX = ['INITIATED', 'DOCS_SUBMITTED', 'SCREENED', 'CLASSIFIED'];
const OUTCOMES = ['APPROVED', 'REJECTED', 'MANUAL_REVIEW'];

/** The states a case entered, in timeline order, read from the rendered timeline. */
async function timelineStates(timeline: Locator): Promise<string[]> {
  const entries = timeline.locator('[data-testid="timeline-event"][data-to]');
  return entries.evaluateAll((els) => els.map((el) => el.getAttribute('data-to') ?? ''));
}

test('AC-04 the timeline shows the allowed lifecycle order and an approved case has no override controls', async ({
  page,
  browser,
}) => {
  const caseId = await registerAndSubmit(page, lowRiskLead({ full_name: 'Hana Lifecycle Test' }));
  await expect(state(page)).toHaveText('Classified');
  expect(await timelineStates(page.getByTestId('timeline'))).toEqual(ALLOWED_PREFIX);

  const analyst = await staffPage(browser, 'analyst');
  await analyst.goto(`/analyst/cases/${caseId}`);
  for (const item of ['ID_PROOF', 'ADDRESS_PROOF', 'PHOTOGRAPH']) {
    const card = analyst.getByTestId(`review-${item}`);
    await card.getByTestId('verify').click();
    await expect(card.getByTestId('doc-status')).toHaveText('VERIFIED');
  }
  await expect(state(analyst)).toHaveText('Approved');
  await analyst.context().close();

  const officer = await staffPage(browser, 'compliance');
  await officer.goto(`/compliance/cases/${caseId}`);
  await expect(state(officer)).toHaveText('Approved');
  const states = await timelineStates(officer.getByTestId('timeline'));
  expect(states.slice(0, 4)).toEqual(ALLOWED_PREFIX);
  expect(states).toHaveLength(5);
  expect(OUTCOMES).toContain(states[4]);
  expect(states[4]).toBe('APPROVED');
  const approved = officer.getByTestId('timeline').locator('[data-testid="timeline-event"][data-to="APPROVED"]');
  await expect(approved).toContainText('Classified to Approved');

  await expect(officer.getByTestId('override-form')).toHaveCount(0);
  await expect(officer.getByTestId('band-form')).toHaveCount(0);
  await expect(officer.getByTestId('submit-override')).toHaveCount(0);
  await expect(officer.getByTestId('submit-band')).toHaveCount(0);
  await officer.context().close();
});
