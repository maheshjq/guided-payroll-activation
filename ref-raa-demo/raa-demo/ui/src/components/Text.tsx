import type { TextProps } from '../types';

// Text renders a single plain-text paragraph. React escapes the `text`
// string automatically; HTML in the value renders as visible characters,
// not as executed markup. No dangerouslySetInnerHTML.

export function Text({ text, emphasis }: TextProps) {
  const emphasisClass = `text--${emphasis ?? 'none'}`;
  return <p className={`text ${emphasisClass}`}>{text}</p>;
}
