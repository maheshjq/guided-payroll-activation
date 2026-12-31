import { describe, test, expect } from 'vitest';
import { readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { renderToString } from 'react-dom/server';
import { render } from '../src/render';
import { UnknownComponentError } from '../src/errors';
import type { Meta, Payload, UISpec } from '../src/types';

// Ported under ref-raa-demo GOV-001 AUTH-059 from Task 16 ui/tests/security.test.tsx
// (commit 26ebe131). SYNTHETIC DATA ONLY: every payload value below is an
// invented test string, never an assurance value (ref-raa-demo CLAUDE.md §10 (d)).

const meta: Meta = { view: 'overview', layout_source: 'fixture' };
const emptyPayload: Payload = {};

// --- Helpers -----------------------------------------------------------------

function collectSourceFiles(dir: string): string[] {
  const out: string[] = [];
  for (const entry of readdirSync(dir, { withFileTypes: true })) {
    const full = join(dir, entry.name);
    if (entry.isDirectory()) out.push(...collectSourceFiles(full));
    else if (/\.(ts|tsx)$/.test(entry.name)) out.push(full);
  }
  return out;
}

// Strip /* ... */ block comments and // ... line comments before scanning.
// Otherwise a docstring that MENTIONS an anti-pattern (to say "we do NOT
// use it") would trip the check. The static scan is a heuristic anyway —
// we care about what executes, not what documentation describes.
function readCodeOnly(file: string): string {
  return readFileSync(file, 'utf-8')
    .replace(/\/\*[\s\S]*?\*\//g, '')
    .replace(/\/\/[^\n]*/g, '');
}

// --- Tests -------------------------------------------------------------------

describe('renderer security', () => {
  test('an unsupported component type is rejected deterministically', () => {
    const spec = {
      version: 'raa-v0',
      meta,
      nodes: [{ component: 'Iframe', props: { src: 'https://evil.example' } }],
    } as unknown as UISpec;
    expect(() => render(spec, emptyPayload)).toThrow(UnknownComponentError);
  });

  test('an unsupported component type throws the same error on every call (deterministic)', () => {
    const spec = {
      version: 'raa-v0',
      meta,
      nodes: [{ component: 'Iframe', props: {} }],
    } as unknown as UISpec;
    for (let i = 0; i < 10; i++) {
      expect(() => render(spec, emptyPayload)).toThrow(UnknownComponentError);
    }
  });

  test('HTML markup inside a bound value renders as escaped text, not executable HTML', () => {
    const spec: UISpec = {
      version: 'raa-v0',
      meta,
      nodes: [
        {
          component: 'Text',
          props: { text: { $bind: 'overview.report_status', member: 'task' } },
        },
      ],
    };
    const payload: Payload = {
      'overview.report_status': { task: '<script>alert("bad")</script>', date: null, status: null },
    };
    const html = renderToString(render(spec, payload));
    expect(html).not.toContain('<script>');
    expect(html).toContain('&lt;script&gt;');
  });

  test('a missing bound value renders as "Unavailable", never invented', () => {
    const spec: UISpec = {
      version: 'raa-v0',
      meta,
      nodes: [
        {
          component: 'Text',
          props: { text: { $bind: 'overview.report_status', member: 'date' } },
        },
      ],
    };
    const html = renderToString(render(spec, emptyPayload));
    expect(html).toContain('Unavailable');
  });

  test('unknown props do not become DOM attributes (defence-in-depth)', () => {
    // Bypass TypeScript to smuggle an unexpected prop past the type system.
    // The validator would normally catch this; the renderer defends anyway
    // because each Component destructures only its declared props.
    const spec = {
      version: 'raa-v0',
      meta,
      nodes: [
        {
          component: 'Alert',
          props: {
            severity: 'info',
            title: 'Synthetic title',
            onclick: 'alert(1)', // hostile prop
            onmouseover: 'alert(2)', // hostile prop
            'data-not-declared': 'x', // silently-dropped prop
          },
        },
      ],
    } as unknown as UISpec;
    const html = renderToString(render(spec, emptyPayload));
    expect(html).not.toContain('onclick');
    expect(html).not.toContain('onmouseover');
    expect(html).not.toContain('alert(');
    expect(html).not.toContain('data-not-declared');
  });

  test('no source file uses dangerouslySetInnerHTML', () => {
    for (const file of collectSourceFiles('src')) {
      const content = readCodeOnly(file);
      expect(content, `${file} uses dangerouslySetInnerHTML`).not.toMatch(
        /dangerouslySetInnerHTML/,
      );
    }
  });

  test('no source file uses eval(', () => {
    for (const file of collectSourceFiles('src')) {
      const content = readCodeOnly(file);
      expect(content, `${file} calls eval(`).not.toMatch(/\beval\s*\(/);
    }
  });

  test('no source file uses new Function(', () => {
    for (const file of collectSourceFiles('src')) {
      const content = readCodeOnly(file);
      expect(content, `${file} constructs new Function(`).not.toMatch(
        /new\s+Function\s*\(/,
      );
    }
  });

  test('no source file uses dynamic import(...)', () => {
    // `\bimport\s*\(` matches `import(` as a call. Static `import { X } from '...'`
    // has `{` (or a name) after `import ` — not a paren — so does not match.
    for (const file of collectSourceFiles('src')) {
      const content = readCodeOnly(file);
      expect(content, `${file} uses dynamic import()`).not.toMatch(
        /\bimport\s*\(/,
      );
    }
  });
});
