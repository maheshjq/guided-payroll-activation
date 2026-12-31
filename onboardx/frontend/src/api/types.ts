// Shapes from specs/api_contract.md and docs/architecture.md (extra read-only fields noted).

export type Role = 'PROSPECT' | 'KYC_ANALYST' | 'COMPLIANCE_OFFICER' | 'ADMIN';
export type StaffRole = Exclude<Role, 'PROSPECT'>;
export type CaseState =
  | 'INITIATED'
  | 'DOCS_SUBMITTED'
  | 'SCREENED'
  | 'CLASSIFIED'
  | 'MANUAL_REVIEW'
  | 'APPROVED'
  | 'REJECTED';
export type RiskBand = 'LOW' | 'MEDIUM' | 'HIGH';

export interface ApiErrorBody {
  error: string;
  message: string;
  details: Record<string, unknown>;
}

export interface ProductChecklist {
  product: string;
  checklist_version: number;
  items: { item: string; accepted_types: string[] }[];
}

export interface LoginResponse {
  token: string;
  role: StaffRole;
  username: string;
}

export interface LeadInput {
  full_name: string;
  email: string;
  phone: string;
  date_of_birth: string;
  product: string;
  income_band: string;
  occupation_category: string;
  geography: string;
}

export interface ChecklistEntry {
  item: string;
  satisfied: boolean;
  latest_document_id: number | null;
  accepted_types: string[];
}

export interface LeadResponse {
  case_id: string;
  prospect_token: string;
  state: CaseState;
  checklist: ChecklistEntry[];
}

export type DocumentStatus = 'UPLOADED' | 'VERIFIED' | 'REJECTED';

export interface CaseDocument {
  document_id: number;
  checklist_item: string;
  filename: string;
  size_bytes: number;
  document_type: string;
  recognised: boolean;
  confidence_bp: number;
  flags: string[];
  status: DocumentStatus;
  rejection_reason: string | null;
  uploaded_at: string;
}

export interface ScreeningHit {
  entry_id: string;
  list_type: string;
  rule: string;
}

export interface TimelineEvent {
  at: string;
  event: string;
  from: string | null;
  to: string | null;
  actor: string;
  detail: string | null;
}

export interface OverrideRecord {
  kind?: string;
  actor: string;
  from?: string | null;
  to?: string | null;
  reason_code: string;
  comment: string;
  at?: string;
  [key: string]: unknown;
}

export interface CaseObject {
  case_id: string;
  product: string;
  state: CaseState;
  created_at: string;
  prospect?: Record<string, string> | null;
  checklist: ChecklistEntry[];
  documents: CaseDocument[];
  screening: { hits: ScreeningHit[]; screened_at: string } | null;
  risk: { band: RiskBand; score: number; rule_version: string } | null;
  decision: { outcome: string; reason_codes: string[]; actor: string; decided_at: string } | null;
  account: { account_number: string } | null;
  overrides?: OverrideRecord[];
  timeline: TimelineEvent[];
}

export interface NotificationRow {
  channel: string;
  template: string;
  state: string;
  created_at: string;
}

export interface AnalystCaseRow {
  case_id: string;
  product: string;
  state: CaseState;
  pending_documents: number;
  created_at: string;
}

export interface ComplianceQueueRow {
  case_id: string;
  product: string;
  risk_band: RiskBand | null;
  reason_codes: string[];
  entered_review_at: string;
}

export interface ChecklistVersion {
  checklist_version_id: number;
  product: string;
  version: number;
  items: { item: string; accepted_types: string[] }[];
  created_at: string;
}

export type RulePoints = Record<string, Record<string, number>>;

export interface RuleVersion {
  version_id: string;
  name: string;
  status: 'DRAFT' | 'PUBLISHED';
  low_max: number;
  medium_max: number;
  points: RulePoints;
  created_at?: string;
  published_at: string | null;
}

export interface WatchlistEntry {
  entry_id: string;
  full_name: string;
  list_type: string;
  source: string;
  added_at: string;
}

export interface StaffUser {
  username: string;
  role: StaffRole;
  created_at: string;
}

export interface ReportsSummary {
  tat_by_product: Record<string, { decided_cases: number; avg_seconds: number | null }>;
  funnel: Record<string, number>;
  manual_review_backlog: { count: number; oldest_age_seconds: number | null };
  avg_time_per_stage: { from: string; to: string; count: number; avg_seconds: number | null }[];
  top_rejection_reasons: { reason_code: string; count: number }[];
  dropped_leads: number;
}
