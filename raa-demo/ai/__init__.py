"""AI-assisted UISpec generation for the RAA demonstration.

Newly written under ref-raa-demo GOV-001 AUTH-068 (HRD-054 D-54-5): nothing in this
package is copied from the earlier project.

THE MODEL PROPOSES. THE APPLICATION DECIDES. A model may propose a layout
(component names, approved labels and binding keys). It never sees, produces
or changes an assurance value: values come only from the deterministic
report adapter, and only after the proposed layout has been accepted.

Only a FakeGateway exists under AUTH-068. No provider SDK is imported
anywhere in this package; live providers are out of scope (Ph6, Ph7).
"""

from ai import config, errors, gateway, models, uispec

__all__ = ["config", "errors", "gateway", "models", "uispec"]
