import { createElement, Fragment, type ReactElement } from 'react';
import type { Node, Payload, UISpec, View } from './types';
import { UNAVAILABLE_TEXT, VIEW_BINDING_KEYS } from './types';
import { componentRegistry } from './registry';
import { UnknownComponentError } from './errors';

/**
 * Render an approved RAA UISpec into a React element tree, resolving its
 * bindings against the in-memory payload.
 *
 * Adapted under ref-raa-demo GOV-001 AUTH-059 from Task 16 ui/src/render.tsx (commit 26ebe131).
 *
 * PRECONDITION: `uiSpec` has already passed `domain/validator.py`. This
 * function does NOT re-run the full contract check. It defends only its
 * own trust boundaries:
 *   - every `component` string must be a key in the frozen registry;
 *   - every binding key must be permitted in the spec's view;
 *   - Text may bind only the three overview.report_status members (D-46-1).
 *
 * Values come ONLY from the payload, never from the UISpec. A missing or
 * null value is passed as null and displayed as "Unavailable"; it is never
 * invented, repaired or reconstructed (HRD-039 D2B-04). For the layout
 * component Text, which renders a string, a null value is replaced by the
 * fixed text "Unavailable".
 *
 * The renderer:
 *   - does NOT execute strings from the UISpec or the payload as code,
 *   - does NOT call eval(), Function(), or dynamic import(),
 *   - does NOT use dangerouslySetInnerHTML,
 *   - does NOT spread props onto DOM elements (each component in
 *     ui/src/components/ destructures only its declared props),
 *   - does NOT modify the input UISpec or the payload.
 *
 * DETERMINISM: given the same UISpec and payload, this function calls
 * React.createElement in the same order with the same arguments each
 * time, producing an equivalent element tree every call.
 */
export function render(uiSpec: UISpec, payload: Payload): ReactElement {
  const view = uiSpec.meta.view;
  return createElement(
    Fragment,
    null,
    ...uiSpec.nodes.map((node, i) => renderNode(node, view, payload, String(i))),
  );
}

type BindingLike = { $bind: string; member?: string };

function isBinding(value: unknown): value is BindingLike {
  return (
    typeof value === 'object' &&
    value !== null &&
    !Array.isArray(value) &&
    typeof (value as { $bind?: unknown }).$bind === 'string'
  );
}

function resolveBinding(
  binding: BindingLike,
  component: string,
  view: View,
  payload: Payload,
): unknown {
  const key = binding.$bind;
  const allowed = VIEW_BINDING_KEYS[view] as readonly string[] | undefined;
  if (!allowed || !allowed.includes(key)) {
    // Never a silent fallback: a key outside the view's catalogue means the
    // validator missed it or was bypassed.
    throw new Error(`Binding key "${key}" is not permitted in view "${view}".`);
  }
  if (component === 'Text') {
    // D-46-1: Text renders only overview.report_status.task, .date or .status.
    const member = binding.member;
    if (key !== 'overview.report_status' || (member !== 'task' && member !== 'date' && member !== 'status')) {
      throw new Error('Text may bind only overview.report_status members task, date or status.');
    }
    const status = Object.prototype.hasOwnProperty.call(payload, key)
      ? (payload as Record<string, unknown>)[key]
      : null;
    if (!status || typeof status !== 'object') return null;
    const value = Object.prototype.hasOwnProperty.call(status, member)
      ? (status as Record<string, unknown>)[member]
      : null;
    return typeof value === 'string' ? value : null;
  }
  if (binding.member !== undefined) {
    throw new Error(`Binding key "${key}" does not take a member selector.`);
  }
  // Own-property lookup only: inherited keys never resolve to anything.
  if (!Object.prototype.hasOwnProperty.call(payload, key)) return null;
  const value = (payload as Record<string, unknown>)[key];
  return value === undefined ? null : value;
}

function renderNode(node: Node, view: View, payload: Payload, key: string): ReactElement {
  const Component = componentRegistry[node.component];
  if (!Component) {
    // The discriminated union type in ./types.ts prevents this branch at
    // compile time for well-typed input. At runtime, however, a JSON blob
    // parsed from an external source has no type discipline — so we
    // enforce it explicitly and throw on unknown names.
    throw new UnknownComponentError((node as { component: string }).component);
  }

  // Resolve bound props. Literal props (approved labels and enums) pass
  // through as-is. A new object is built; the UISpec is never mutated.
  const resolved: Record<string, unknown> = {};
  for (const [name, value] of Object.entries(node.props as unknown as Record<string, unknown>)) {
    if (isBinding(value)) {
      const v = resolveBinding(value, node.component, view, payload);
      resolved[name] = node.component === 'Text' && v === null ? UNAVAILABLE_TEXT : v;
    } else {
      resolved[name] = value;
    }
  }

  // Each Component in ./components/ destructures only its declared props,
  // so any unexpected keys that slip past the validator are dropped and
  // never reach the DOM.
  return createElement(Component, { ...resolved, key });
}
