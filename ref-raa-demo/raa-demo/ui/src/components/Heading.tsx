import type { HeadingProps } from '../types';

// Heading has no children per the v0 contract. Level is restricted to 1|2|3.

export function Heading({ text, level }: HeadingProps) {
  if (level === 1) return <h1 className="heading heading--1">{text}</h1>;
  if (level === 2) return <h2 className="heading heading--2">{text}</h2>;
  return <h3 className="heading heading--3">{text}</h3>;
}
