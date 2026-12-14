/**
 * Thrown by the renderer when the UISpec references a component name that
 * is not in the approved registry. The renderer never falls back silently
 * on an unknown name — a spec that reaches the renderer with an unknown
 * component name means the validator missed it or was bypassed, and either
 * case must surface immediately.
 */
export class UnknownComponentError extends Error {
  public readonly componentName: string;

  constructor(componentName: string) {
    super(
      `Unknown component "${componentName}": not present in the approved ` +
        `component registry. The renderer refuses to substitute another ` +
        `component. Check that the UISpec passed the domain validator ` +
        `before rendering.`,
    );
    this.name = 'UnknownComponentError';
    this.componentName = componentName;
  }
}
