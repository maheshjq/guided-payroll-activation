// Typed client for specs/api_contract.md. One function per endpoint; errors become ApiError.
import type {
  AnalystCaseRow,
  ApiErrorBody,
  CaseDocument,
  CaseObject,
  ChecklistVersion,
  ComplianceQueueRow,
  LeadInput,
  LeadResponse,
  LoginResponse,
  NotificationRow,
  ProductChecklist,
  ReportsSummary,
  RulePoints,
  RuleVersion,
  StaffUser,
  WatchlistEntry,
} from './types';

const BASE = '/api';

export class ApiError extends Error {
  readonly status: number;
  readonly code: string;
  readonly details: Record<string, unknown>;

  constructor(status: number, code: string, message: string, details: Record<string, unknown> = {}) {
    super(message);
    this.name = 'ApiError';
    this.status = status;
    this.code = code;
    this.details = details;
  }

  /** Field errors from a VALIDATION_ERROR envelope. */
  get fields(): Record<string, string> {
    const f = this.details.fields;
    return f && typeof f === 'object' ? (f as Record<string, string>) : {};
  }
}

interface Options {
  method?: string;
  token?: string | null;
  json?: unknown;
  form?: FormData;
}

function isEnvelope(value: unknown): value is ApiErrorBody {
  return !!value && typeof value === 'object' && typeof (value as ApiErrorBody).error === 'string';
}

async function request<T>(path: string, opts: Options = {}): Promise<T> {
  const headers: Record<string, string> = {};
  let body: BodyInit | undefined;
  if (opts.token) headers.Authorization = `Bearer ${opts.token}`;
  if (opts.json !== undefined) {
    headers['Content-Type'] = 'application/json';
    body = JSON.stringify(opts.json);
  } else if (opts.form) {
    body = opts.form;
  }
  const res = await fetch(`${BASE}${path}`, {
    method: opts.method ?? (body === undefined ? 'GET' : 'POST'),
    headers,
    body,
  });
  const text = await res.text();
  let data: unknown = null;
  if (text) {
    try {
      data = JSON.parse(text);
    } catch {
      data = null;
    }
  }
  if (!res.ok) {
    if (isEnvelope(data)) throw new ApiError(res.status, data.error, data.message, data.details ?? {});
    throw new ApiError(res.status, `HTTP_${res.status}`, `Request failed with status ${res.status}`);
  }
  return data as T;
}

// Public
export const health = () => request<{ status: string }>('/health');
export const listProducts = () => request<ProductChecklist[]>('/products');
export const login = (username: string, password: string) =>
  request<LoginResponse>('/auth/login', { json: { username, password } });
export const registerLead = (lead: LeadInput) => request<LeadResponse>('/leads', { json: lead });

// Case
const casePath = (caseId: string) => `/cases/${encodeURIComponent(caseId)}`;
export const getCase = (caseId: string, token: string) => request<CaseObject>(casePath(caseId), { token });
export function uploadDocument(caseId: string, checklistItem: string, file: File, token: string) {
  const form = new FormData();
  form.append('checklist_item', checklistItem);
  form.append('file', file, file.name);
  return request<CaseDocument>(`${casePath(caseId)}/documents`, { form, token });
}
export const submitCase = (caseId: string, token: string) =>
  request<CaseObject>(`${casePath(caseId)}/submit`, { method: 'POST', token });
export const listNotifications = (caseId: string, token: string) =>
  request<NotificationRow[]>(`${casePath(caseId)}/notifications`, { token });

// KYC analyst
export const analystCases = (token: string, state?: string) =>
  request<AnalystCaseRow[]>(`/analyst/cases${state ? `?state=${encodeURIComponent(state)}` : ''}`, { token });
export const reviewDocument = (documentId: number, decision: 'VERIFIED' | 'REJECTED', reasonCode: string | null, token: string) =>
  request<CaseObject>(`/analyst/documents/${documentId}/review`, {
    json: { decision, reason_code: reasonCode },
    token,
  });
export const raiseQuery = (caseId: string, message: string, token: string) =>
  request<{ query_id: number }>(`/analyst/cases/${encodeURIComponent(caseId)}/queries`, { json: { message }, token });

// Compliance officer
export const complianceQueue = (token: string) => request<ComplianceQueueRow[]>('/compliance/queue', { token });
export const overrideDecision = (
  caseId: string,
  decision: 'APPROVE' | 'REJECT',
  reasonCode: string,
  comment: string,
  token: string,
) =>
  request<CaseObject>(`/compliance/cases/${encodeURIComponent(caseId)}/override`, {
    json: { decision, reason_code: reasonCode, comment },
    token,
  });
export const overrideRiskBand = (caseId: string, riskBand: string, reasonCode: string, comment: string, token: string) =>
  request<CaseObject>(`/compliance/cases/${encodeURIComponent(caseId)}/risk-band-override`, {
    json: { risk_band: riskBand, reason_code: reasonCode, comment },
    token,
  });

// Admin
export const listChecklists = (token: string) => request<ChecklistVersion[]>('/admin/checklists', { token });
export const createChecklist = (product: string, items: string[], token: string) =>
  request<ChecklistVersion>('/admin/checklists', { json: { product, items }, token });
export const listRuleVersions = (token: string) => request<RuleVersion[]>('/admin/rule-versions', { token });
export const createRuleDraft = (name: string, token: string) =>
  request<RuleVersion>('/admin/rule-versions', { json: { name }, token });
export const updateRuleVersion = (
  versionId: string,
  body: { low_max: number; medium_max: number; points: RulePoints },
  token: string,
) => request<RuleVersion>(`/admin/rule-versions/${encodeURIComponent(versionId)}`, { method: 'PUT', json: body, token });
export const publishRuleVersion = (versionId: string, token: string) =>
  request<RuleVersion>(`/admin/rule-versions/${encodeURIComponent(versionId)}/publish`, { method: 'POST', token });
export const listWatchlist = (token: string) => request<WatchlistEntry[]>('/admin/watchlist', { token });
export const addWatchlistEntry = (fullName: string, listType: string, source: string, token: string) =>
  request<WatchlistEntry>('/admin/watchlist', { json: { full_name: fullName, list_type: listType, source }, token });
export const listUsers = (token: string) => request<StaffUser[]>('/admin/users', { token });
export const createUser = (username: string, password: string, role: string, token: string) =>
  request<StaffUser>('/admin/users', { json: { username, password, role }, token });
export const reportsSummary = (token: string) => request<ReportsSummary>('/reports/summary', { token });
