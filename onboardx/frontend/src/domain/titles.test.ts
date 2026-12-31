import { describe, expect, it } from 'vitest';
import { pageTitle } from './titles';

describe('pageTitle', () => {
  it('NFR-04 gives each role screen its own title', () => {
    expect(pageTitle('/')).toBe('Home - OnboardX');
    expect(pageTitle('/reports')).toBe('Reports - OnboardX');
    expect(pageTitle('/compliance/cases/OBX-000001')).toBe('Compliance case - OnboardX');
    expect(pageTitle('/analyst/cases/OBX-000001')).toBe('Analyst case review - OnboardX');
    expect(pageTitle('/admin/')).toBe('Admin console - OnboardX');
  });

  it('falls back to a not found title', () => {
    expect(pageTitle('/nowhere')).toBe('Page not found - OnboardX');
  });
});
