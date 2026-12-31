import { expect, type Browser, type Locator, type Page } from '@playwright/test';

export interface Lead {
  full_name: string;
  email: string;
  phone: string;
  date_of_birth: string;
  product: 'SAVINGS' | 'CURRENT' | 'NRE';
  income_band: string;
  occupation_category: string;
  geography: string;
}

/** Synthetic LOW-risk SAVINGS lead: age 26 to 60, 3L_TO_10L, SALARIED, DOMESTIC_METRO = 25 points. */
export function lowRiskLead(overrides: Partial<Lead> = {}): Lead {
  return {
    full_name: 'Test Prospect Lowrisk',
    email: 'prospect@example.test',
    phone: '+919800000001',
    date_of_birth: '1990-04-12',
    product: 'SAVINGS',
    income_band: '3L_TO_10L',
    occupation_category: 'SALARIED',
    geography: 'DOMESTIC_METRO',
    ...overrides,
  };
}

/** Date of birth that makes the prospect `years` old today (birthday a month ago). */
export function dobForAge(years: number): string {
  const d = new Date();
  d.setUTCMonth(d.getUTCMonth() - 1);
  return `${d.getUTCFullYear() - years}-${String(d.getUTCMonth() + 1).padStart(2, '0')}-01`;
}

export const SAVINGS_FILES: Record<string, string> = {
  ID_PROOF: 'pan_card.pdf',
  ADDRESS_PROOF: 'utility_bill.pdf',
  PHOTOGRAPH: 'photograph.jpg',
};

export async function fillLeadForm(page: Page, lead: Lead): Promise<void> {
  await page.getByLabel('Full name').fill(lead.full_name);
  await page.getByLabel('Email').fill(lead.email);
  await page.getByLabel('Phone').fill(lead.phone);
  await page.getByLabel('Date of birth').fill(lead.date_of_birth);
  await page.getByLabel('Product').selectOption(lead.product);
  await page.getByLabel('Income band').selectOption(lead.income_band);
  await page.getByLabel('Occupation').selectOption(lead.occupation_category);
  await page.getByLabel('Geography').selectOption(lead.geography);
}

/** Registers a lead through the UI and returns the case id; leaves the page on the registration result. */
export async function registerLead(page: Page, lead: Lead): Promise<string> {
  await page.goto('/apply');
  await fillLeadForm(page, lead);
  await page.getByRole('button', { name: 'Register' }).click();
  const caseId = page.getByTestId('registration-success').getByTestId('case-id');
  await expect(caseId).toHaveText(/^OBX-\d{6}$/);
  return (await caseId.textContent()) ?? '';
}

export function itemCard(page: Page, item: string): Locator {
  return page.getByTestId(`item-${item}`);
}

/** Uploads a synthetic file with the given name for one checklist item and waits for the classification. */
export async function upload(page: Page, item: string, filename: string): Promise<void> {
  const card = itemCard(page, item);
  await card.getByTestId(`upload-${item}`).setInputFiles({
    name: filename,
    mimeType: 'application/octet-stream',
    buffer: Buffer.from(`synthetic ${filename}`),
  });
  await expect(card.getByTestId('doc-filename')).toHaveText(filename);
}

/** Uses the in-page "Sample documents" helper to create and upload a named file. */
export async function uploadSample(page: Page, item: string, filename: string): Promise<void> {
  const card = itemCard(page, item);
  const samples = card.getByTestId('sample-documents');
  if ((await samples.getAttribute('open')) === null) await samples.getByText('Sample documents').click();
  await card.getByRole('button', { name: filename, exact: true }).click();
  await expect(card.getByTestId('doc-filename')).toHaveText(filename);
}

export async function registerAndSubmit(page: Page, lead: Lead, files = SAVINGS_FILES): Promise<string> {
  const caseId = await registerLead(page, lead);
  await page.getByTestId('continue-to-documents').click();
  for (const [item, name] of Object.entries(files)) await upload(page, item, name);
  await page.getByTestId('submit-case').click();
  await expect(page.getByTestId('submit-case')).toHaveCount(0);
  return caseId;
}

export async function staffLogin(page: Page, username: 'analyst' | 'compliance' | 'admin'): Promise<void> {
  await page.goto('/login');
  await page.getByLabel('Username').fill(username);
  await page.getByLabel('Password').fill(`${username}123`);
  await page.getByRole('button', { name: 'Log in' }).click();
  await expect(page.getByTestId('role-label')).toBeVisible();
}

/** A second, independent browser session for a staff user. */
export async function staffPage(browser: Browser, username: 'analyst' | 'compliance' | 'admin'): Promise<Page> {
  const context = await browser.newContext({ deviceScaleFactor: 1 });
  const page = await context.newPage();
  await staffLogin(page, username);
  return page;
}

export function state(page: Page): Locator {
  return page.getByTestId('case-summary').getByTestId('state-badge');
}

export function masks(page: Page): Locator[] {
  return [page.getByTestId('timestamp'), page.getByTestId('case-id'), page.getByTestId('duration'), page.getByTestId('risk-score')];
}
