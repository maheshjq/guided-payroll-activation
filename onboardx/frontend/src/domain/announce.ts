import type { CaseDocument } from '../api/types';
import { bpToPercent } from './format';
import { flagLabel, humanise, itemLabel, reasonLabel } from './labels';

/**
 * Text for an item's polite live region (WCAG 4.1.3): upload progress, then the
 * classification result, any flags and the next action. Empty when there is nothing to say.
 */
export function uploadAnnouncement(
  item: string,
  doc: CaseDocument | undefined,
  busy: boolean,
  replacementNeeded: boolean,
): string {
  const label = itemLabel(item);
  if (busy) return `Uploading file for ${label}.`;
  if (!doc) return '';
  const parts = [
    `${label}: ${doc.filename} classified as ${humanise(doc.document_type)}, ${bpToPercent(doc.confidence_bp)} confidence.`,
    `Status ${humanise(doc.status).toLowerCase()}.`,
  ];
  if (doc.rejection_reason) parts.push(`Rejected: ${reasonLabel(doc.rejection_reason)}.`);
  if (doc.flags.length > 0) parts.push(`Flags: ${doc.flags.map(flagLabel).join(', ')}.`);
  if (replacementNeeded) parts.push('Please upload a replacement for this item.');
  return parts.join(' ');
}
