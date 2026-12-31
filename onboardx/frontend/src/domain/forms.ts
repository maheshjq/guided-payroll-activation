import { COMMENT_MAX, COMMENT_MIN } from './constants';

/** Override comments must be 10 to 500 characters (manual-review_spec.md). */
export function commentError(comment: string): string | null {
  const n = comment.trim().length;
  if (n < COMMENT_MIN || n > COMMENT_MAX) return `Comment must be ${COMMENT_MIN} to ${COMMENT_MAX} characters`;
  return null;
}

/** Parses a whole-number input; returns null for anything that is not an integer (NFR-01). */
export function parseInteger(value: string): number | null {
  const text = value.trim();
  return /^-?\d+$/.test(text) ? Number(text) : null;
}
