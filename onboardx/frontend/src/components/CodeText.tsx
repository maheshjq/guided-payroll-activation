import { codeLabel, isCode } from '../domain/labels';

/**
 * A readable label for an internal code, with the code kept visible as small secondary
 * text and in the title attribute. Free text is shown unchanged.
 */
export function CodeText({ value, secondary = true }: { value: string; secondary?: boolean }) {
  if (!isCode(value)) return <>{value}</>;
  const label = codeLabel(value);
  return (
    <span title={value} data-code={value}>
      {label}
      {secondary && label !== value && <code className="code-secondary">{value}</code>}
    </span>
  );
}
