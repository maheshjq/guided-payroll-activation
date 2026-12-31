import { describe, test, expect } from 'vitest';
import { componentRegistry } from '../src/registry';
import { APPROVED_COMPONENT_NAMES } from '../src/types';

// Ported under ref-raa-demo GOV-001 AUTH-059 from Task 16 ui/tests/registry.test.ts
// (commit 26ebe131). The approved vocabulary is fixed by HRD-046 D-46-1.

const EXPECTED_NAMES = [
  'Alert',
  'EvidenceList',
  'FindingsTable',
  'Heading',
  'MetricTile',
  'RecommendationList',
  'StatusBadge',
  'Text',
];

describe('componentRegistry', () => {
  test('exposes exactly the eight approved component names — no more, no less', () => {
    const registryKeys = Object.keys(componentRegistry).sort();
    const approvedNames = [...APPROVED_COMPONENT_NAMES].sort();
    expect(registryKeys).toEqual(approvedNames);
    expect(registryKeys).toEqual(EXPECTED_NAMES);
  });

  test('is frozen so a new component cannot be injected at runtime', () => {
    expect(Object.isFrozen(componentRegistry)).toBe(true);
    // Attempting to add a key on a frozen object is a no-op in non-strict
    // mode and throws in strict mode. Either way, the key must NOT appear.
    try {
      (componentRegistry as unknown as Record<string, unknown>).Iframe = () => null;
    } catch {
      // ignore — strict-mode TypeError is expected here
    }
    expect('Iframe' in componentRegistry).toBe(false);
  });

  test('every registry value is a component function', () => {
    for (const [name, Component] of Object.entries(componentRegistry)) {
      expect(typeof Component, `${name} is not a function`).toBe('function');
    }
  });
});
