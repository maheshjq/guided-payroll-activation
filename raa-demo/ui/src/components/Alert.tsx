import type { AlertProps } from '../types';

// Alert is also the shape used at the root when the model returns the
// refusal spec. Semantic role="alert" so assistive tech announces it.

export function Alert({ severity, title, body }: AlertProps) {
  return (
    <div role="alert" className={`alert alert--${severity}`}>
      <h2 className="alert__title">{title}</h2>
      {body ? <p className="alert__body">{body}</p> : null}
    </div>
  );
}
