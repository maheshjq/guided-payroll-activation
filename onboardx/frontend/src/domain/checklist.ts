import type { CaseDocument, ChecklistEntry } from '../api/types';

export interface ChecklistProgress {
  satisfied: number;
  total: number;
  percent: number;
  complete: boolean;
  missing: string[];
}

export function checklistProgress(checklist: ChecklistEntry[]): ChecklistProgress {
  const total = checklist.length;
  const satisfied = checklist.filter((c) => c.satisfied).length;
  return {
    satisfied,
    total,
    percent: total === 0 ? 0 : Math.trunc((satisfied * 100) / total),
    complete: total > 0 && satisfied === total,
    missing: checklist.filter((c) => !c.satisfied).map((c) => c.item),
  };
}

export function latestDocument(entry: ChecklistEntry, documents: CaseDocument[]): CaseDocument | undefined {
  if (entry.latest_document_id === null) return undefined;
  return documents.find((d) => d.document_id === entry.latest_document_id);
}

/** A rejected or flagged document should be replaced (AC-09). */
export function needsReupload(doc: CaseDocument | undefined): boolean {
  if (!doc) return false;
  return doc.status === 'REJECTED' || doc.flags.length > 0;
}
