import { describe, expect, it, vi } from 'vitest';
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { LeadForm } from './LeadForm';

async function fillValid() {
  const user = userEvent.setup();
  await user.type(screen.getByLabelText('Full name'), 'Asha Test');
  await user.type(screen.getByLabelText('Email'), 'asha@example.test');
  await user.type(screen.getByLabelText('Phone'), '+919812345678');
  await user.type(screen.getByLabelText('Date of birth'), '1995-01-01');
  await user.selectOptions(screen.getByLabelText('Product'), 'NRE');
  await user.selectOptions(screen.getByLabelText('Income band'), '3L_TO_10L');
  await user.selectOptions(screen.getByLabelText('Occupation'), 'SALARIED');
  await user.selectOptions(screen.getByLabelText('Geography'), 'DOMESTIC_METRO');
  return user;
}

describe('LeadForm', () => {
  it('AC-01 shows field errors and does not submit invalid details', async () => {
    const onSubmit = vi.fn();
    render(<LeadForm onSubmit={onSubmit} today="2026-06-01" />);
    const user = userEvent.setup();
    await user.type(screen.getByLabelText('Full name'), 'A');
    await user.click(screen.getByRole('button', { name: 'Register' }));
    expect(onSubmit).not.toHaveBeenCalled();
    expect(screen.getByTestId('error-full_name')).toHaveTextContent('must be 2 to 100 characters');
    expect(screen.getByTestId('error-email')).toBeInTheDocument();
    expect(screen.getByTestId('error-income_band')).toHaveTextContent('Select an income band');
  });

  it('AC-01 moves focus to the first invalid field on submit', async () => {
    render(<LeadForm onSubmit={vi.fn()} today="2026-06-01" />);
    const user = userEvent.setup();
    await user.type(screen.getByLabelText('Full name'), 'Asha Test');
    await user.click(screen.getByRole('button', { name: 'Register' }));
    expect(screen.getByLabelText('Email')).toHaveFocus();
  });

  it('AC-01 shows persistent format hints linked to the inputs', async () => {
    render(<LeadForm onSubmit={vi.fn()} today="2026-06-01" />);
    const phone = screen.getByLabelText('Phone');
    expect(phone).not.toHaveAttribute('placeholder');
    expect(phone).toHaveAccessibleDescription('Format: 10 to 15 digits, optional leading +');
    await userEvent.setup().type(phone, '12');
    expect(screen.getByTestId('hint-phone')).toBeVisible();
    await userEvent.setup().click(screen.getByRole('button', { name: 'Register' }));
    expect(phone.getAttribute('aria-describedby')).toBe('phone-hint phone-error');
  });

  it('AC-01 shows NRE as an acronym in the product list', () => {
    render(<LeadForm onSubmit={vi.fn()} today="2026-06-01" />);
    expect(screen.getByRole('option', { name: 'NRE' })).toBeInTheDocument();
    expect(screen.getByRole('option', { name: '10 to 25 lakh' })).toBeInTheDocument();
  });

  it('AC-01 submits trimmed valid details', async () => {
    const onSubmit = vi.fn();
    render(<LeadForm onSubmit={onSubmit} today="2026-06-01" />);
    const user = await fillValid();
    await user.click(screen.getByRole('button', { name: 'Register' }));
    expect(onSubmit).toHaveBeenCalledWith({
      full_name: 'Asha Test',
      email: 'asha@example.test',
      phone: '+919812345678',
      date_of_birth: '1995-01-01',
      product: 'NRE',
      income_band: '3L_TO_10L',
      occupation_category: 'SALARIED',
      geography: 'DOMESTIC_METRO',
    });
  });

  it('AC-01.3 shows server field errors returned by the API', () => {
    render(<LeadForm onSubmit={vi.fn()} today="2026-06-01" serverErrors={{ product: 'must be one of SAVINGS' }} />);
    expect(screen.getByTestId('error-product')).toHaveTextContent('Select a product');
  });
});
