// TypeScript types for the RAA demonstration UISpec layout contract.
//
// Adapted under ref-raa-demo GOV-001 AUTH-059 from Task 16 ui/src/types.ts (commit 26ebe131).
// Source of truth: ref-raa-demo GOV-001 HRD-046 (D-46-1 to D-46-5 and report_mapping).
// The machine-checkable schema is raa-demo/schemas/raa-uispec.schema.json,
// created under a separate authority. If either changes, this file must change
// with it.
//
// A UISpec carries LAYOUT ONLY: component names, approved literal labels and
// binding keys. Assurance values are never part of a UISpec; they arrive in a
// separate in-memory payload and are resolved by the renderer at render time.

// --- Views --------------------------------------------------------------------

export type View = 'overview' | 'findings' | 'governance' | 'recommendations';

export const APPROVED_VIEWS: readonly View[] = [
  'overview',
  'findings',
  'governance',
  'recommendations',
] as const;

// Display text for a value that is missing or null (HRD-039 D2B-04).
export const UNAVAILABLE_TEXT = 'Unavailable';

// --- Payload value shapes ------------------------------------------------------
//
// Every value is copied verbatim from the reports by the adapter (HRD-046
// report_mapping R-1 to R-9). Nothing here is parsed, calculated or rounded.

export type TextValue = string | null;

export interface TableValue {
  readonly columns: readonly string[];
  readonly rows: readonly (readonly (string | null)[])[];
}

export interface ListItemValue {
  readonly title: string | null;
  readonly body: string | null;
}

// Recommendation item status is not in the reports and stays null (A-6).
export interface RecommendationItemValue extends ListItemValue {
  readonly status: null;
}

export type ReportStatusMember = 'task' | 'date' | 'status';

export interface ReportStatusValue {
  readonly task: string | null;
  readonly date: string | null;
  readonly status: string | null;
}

// --- The 20 binding keys of this repository's adapter (GOV-001 HRD-017) ------

export interface PayloadShape {
  'overview.document_status': TextValue;
  'overview.report_status': ReportStatusValue | null;
  'overview.summary': TextValue;
  'overview.claude_version': TextValue;
  'overview.operating_mode': TextValue;
  'overview.preflight_head': TextValue;
  'overview.integrity_after': TableValue | null;
  'findings.test_cases': TableValue | null;
  'findings.safety_observations': readonly ListItemValue[] | null;
  'findings.common_observations': readonly ListItemValue[] | null;
  'findings.skill_observations': readonly ListItemValue[] | null;
  'governance.document_control': TableValue | null;
  'governance.environment': TableValue | null;
  'governance.preflight': TableValue | null;
  'governance.preflight_hashes': TableValue | null;
  'governance.deviations': TableValue | null;
  'governance.limitations': readonly ListItemValue[] | null;
  'governance.evidence_references': readonly ListItemValue[] | null;
  'recommendations.items': readonly RecommendationItemValue[] | null;
  'recommendations.outcome_context': TextValue;
}

export type BindingKey = keyof PayloadShape;

// Keys allowed in a given view: each key is allowed only in its own view.
export type KeysForView<V extends View> = Extract<BindingKey, `${V}.${string}`>;

export const VIEW_BINDING_KEYS: Readonly<Record<View, readonly BindingKey[]>> = Object.freeze({
  overview: Object.freeze([
    'overview.document_status',
    'overview.report_status',
    'overview.summary',
    'overview.claude_version',
    'overview.operating_mode',
    'overview.preflight_head',
    'overview.integrity_after',
  ] as const),
  findings: Object.freeze([
    'findings.test_cases',
    'findings.safety_observations',
    'findings.common_observations',
    'findings.skill_observations',
  ] as const),
  governance: Object.freeze([
    'governance.document_control',
    'governance.environment',
    'governance.preflight',
    'governance.preflight_hashes',
    'governance.deviations',
    'governance.limitations',
    'governance.evidence_references',
  ] as const),
  recommendations: Object.freeze([
    'recommendations.items',
    'recommendations.outcome_context',
  ] as const),
});

// The in-memory payload. Session-only; never persisted (ref-raa-demo CLAUDE.md §10 (d)).
export type Payload = { readonly [K in BindingKey]?: PayloadShape[K] };

// --- Bindings -----------------------------------------------------------------

export interface Binding<K extends BindingKey = BindingKey> {
  readonly $bind: K;
}

// The restricted Text binding: Text may render only these three
// report-status members, verbatim, and no other assurance-data binding.
export interface ReportStatusBinding {
  readonly $bind: 'overview.report_status';
  readonly member: ReportStatusMember;
}

// Keys each RAA component may bind (HRD-046 report_mapping, component column).
export type MetricTileKey =
  | 'overview.summary'
  | 'overview.claude_version'
  | 'overview.operating_mode'
  | 'overview.preflight_head'
  | 'overview.integrity_after';

export type FindingsTableKey =
  | 'findings.test_cases'
  | 'governance.preflight_hashes'
  | 'governance.deviations';

export type EvidenceListKey =
  | 'findings.safety_observations'
  | 'findings.common_observations'
  | 'findings.skill_observations'
  | 'governance.document_control'
  | 'governance.environment'
  | 'governance.preflight'
  | 'governance.limitations'
  | 'governance.evidence_references';

export type StatusBadgeKey =
  | 'overview.document_status'
  | 'recommendations.outcome_context';

export type RecommendationListKey = 'recommendations.items';

// --- Component prop types (what each component receives after resolution) ------

// Layout components (D-46-1). Unchanged from the source: the verbatim
// Heading.tsx, Text.tsx and Alert.tsx depend on these exact shapes.
export interface HeadingProps {
  text: string;
  level: 1 | 2 | 3;
}

export interface TextProps {
  text: string;
  emphasis?: 'none' | 'muted' | 'strong';
}

export interface AlertProps {
  severity: 'info' | 'warning' | 'error';
  title: string;
  body?: string;
}

// RAA-specific components. Bound values arrive resolved; null means missing
// and is displayed as UNAVAILABLE_TEXT by the component.
export interface MetricTileProps {
  label: string;
  value: TextValue | TableValue;
}

export interface FindingsTableProps {
  caption?: string;
  table: TableValue | null;
  // Column whose cells are shown with StatusBadge (findings.reporter_criteria).
  badgeColumn?: string;
}

export interface EvidenceListProps {
  title?: string;
  items: TableValue | readonly ListItemValue[] | null;
}

export interface StatusBadgeProps {
  label?: string;
  status: TextValue;
}

export interface RecommendationListProps {
  title?: string;
  items: readonly RecommendationItemValue[] | null;
}

// --- UISpec node props (layout: literal labels and bindings only) -------------

export interface TextBoundProps {
  text: ReportStatusBinding;
  emphasis?: 'none' | 'muted' | 'strong';
}

export interface MetricTileSpecProps {
  label: string;
  value: Binding<MetricTileKey>;
}

export interface FindingsTableSpecProps {
  caption?: string;
  table: Binding<FindingsTableKey>;
  badgeColumn?: string;
}

export interface EvidenceListSpecProps {
  title?: string;
  items: Binding<EvidenceListKey>;
}

export interface StatusBadgeSpecProps {
  label?: string;
  status: Binding<StatusBadgeKey>;
}

export interface RecommendationListSpecProps {
  title?: string;
  items: Binding<RecommendationListKey>;
}

// --- Discriminated union of Nodes ---------------------------------------------
//
// No component is a container. A view's layout is the ordered `nodes` list
// of the UISpec.

export type Node =
  | { component: 'Heading'; props: HeadingProps }
  | { component: 'Text'; props: TextProps | TextBoundProps }
  | { component: 'Alert'; props: AlertProps }
  | { component: 'MetricTile'; props: MetricTileSpecProps }
  | { component: 'FindingsTable'; props: FindingsTableSpecProps }
  | { component: 'EvidenceList'; props: EvidenceListSpecProps }
  | { component: 'StatusBadge'; props: StatusBadgeSpecProps }
  | { component: 'RecommendationList'; props: RecommendationListSpecProps };

export type ComponentName = Node['component'];

// The approved vocabulary (D-46-1), as a runtime value. Used by the registry
// integrity tests to assert the registry keys match the contract exactly.
export const APPROVED_COMPONENT_NAMES: readonly ComponentName[] = [
  'Heading',
  'Text',
  'Alert',
  'MetricTile',
  'FindingsTable',
  'EvidenceList',
  'StatusBadge',
  'RecommendationList',
] as const;

// --- Top-level UISpec -----------------------------------------------------------

// Layout sources (ref-raa-demo GOV-001 AUTH-068, HRD-054 D-54-1): an approved fixture, or
// a model-proposed layout that passed server-side validation and
// completeness checks. Values never come from the model in either case.
export type LayoutSource = 'fixture' | 'model';

export interface Meta {
  view: View;
  layout_source: LayoutSource;
}

export interface UISpec {
  version: 'raa-v0';
  meta: Meta;
  nodes: Node[];
}
