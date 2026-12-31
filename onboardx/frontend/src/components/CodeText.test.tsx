import { describe, expect, it } from 'vitest';
import { render, screen } from '@testing-library/react';
import { CodeText } from './CodeText';
import { CaseSummary, ProspectDetails, ReasonList } from './CaseSummary';
import { caseFixture } from '../test/fakeApi';

describe('CodeText and case summary labels', () => {
  it('AC-06 shows a readable label with the code as secondary text and title', () => {
    render(<CodeText value="10L_TO_25L" />);
    const el = screen.getByTitle('10L_TO_25L');
    expect(el).toHaveTextContent('10 to 25 lakh');
    expect(el.querySelector('code')).toHaveTextContent('10L_TO_25L');
  });

  it('AC-06 leaves free text unchanged and can hide the secondary code', () => {
    const { container } = render(
      <>
        <CodeText value="Test Person" />
        <CodeText value="NRE" secondary={false} />
      </>,
    );
    expect(container).toHaveTextContent('Test PersonNRE');
    expect(container.querySelector('code')).toBeNull();
  });

  it('AC-06 labels prospect enumerations for staff', () => {
    render(<ProspectDetails data={caseFixture({ prospect: { income_band: '10L_TO_25L', geography: 'DOMESTIC_METRO' } })} />);
    expect(screen.getByTestId('prospect-details')).toHaveTextContent('10 to 25 lakh');
    expect(screen.getByTitle('DOMESTIC_METRO')).toHaveTextContent('Domestic metro');
  });

  it('AC-07 an automatic approval shows no empty reason list', () => {
    render(
      <CaseSummary
        data={caseFixture({
          state: 'APPROVED',
          decision: { outcome: 'APPROVED', reason_codes: [], actor: 'system', decided_at: '2026-01-01T11:00:00Z' },
        })}
      />,
    );
    expect(screen.getByTestId('decision')).not.toHaveTextContent('None');
    expect(screen.queryByTestId('reason-codes')).not.toBeInTheDocument();
  });

  it('AC-07 renders nothing for an empty reason list', () => {
    const { container } = render(<ReasonList codes={[]} />);
    expect(container).toBeEmptyDOMElement();
  });

  it('AC-01 shows the product code only to staff', () => {
    const { unmount } = render(<CaseSummary data={caseFixture({ product: 'NRE' })} />);
    expect(screen.getByTestId('case-product')).toHaveTextContent(/^NRE$/);
    unmount();
    const again = render(<CaseSummary data={caseFixture({ product: 'SAVINGS' })} staff />);
    expect(screen.getByTestId('case-product')).toHaveTextContent('SavingsSAVINGS');
    again.unmount();
    render(<CaseSummary data={caseFixture({ product: 'NRE' })} staff />);
    expect(screen.getByTestId('case-product')).toHaveTextContent(/^NRE$/);
  });
});
