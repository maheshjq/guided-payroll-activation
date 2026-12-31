"""Claude via Vertex AI gateway (Ph6, ref-raa-demo GOV-001 AUTH-069). Newly written.

Implements the ModelGateway protocol on top of the Anthropic Python SDK's
Vertex client. Under AUTH-069 it is exercised ONLY with a stubbed client:
no external model call is authorised until Ph7.

  * The SDK is imported lazily, inside the default client factory, so that
    importing this module never loads it and no other module depends on it.
  * Model, project and region come only from GatewayConfig (environment);
    there is no literal or default for any of them here.
  * Credentials are never read, held or passed by this module: the SDK's own
    credential discovery would apply at call time (Ph7 decides).
  * SDK and auth failures are mapped to the fixed ai/errors.py categories.
    No provider message, response body, prompt or model text is kept in an
    error, logged or returned.
"""

from __future__ import annotations

from typing import Any, Callable, Optional

from ai.config import GatewayConfig
from ai.errors import GenerationError
from ai.models import ModelRequest, ModelResponse

ClientFactory = Callable[[GatewayConfig], Any]


def _default_client_factory(config: GatewayConfig) -> Any:
    from anthropic import AnthropicVertex  # lazy: only when a vertex gateway is created

    return AnthropicVertex(
        project_id=config.gcp_project,
        region=config.gcp_region,
        timeout=config.timeout_seconds,
        max_retries=0,
    )


def _category_for(exc: BaseException) -> str:
    """Map an SDK or auth exception to a fixed category, by class name so the
    mapping does not need the SDK imported (and works with test doubles)."""
    names = {cls.__name__ for cls in type(exc).__mro__}
    module = type(exc).__module__ or ""
    if names & {"APITimeoutError", "DeadlineExceededError", "GatewayTimeoutError", "RequestTimeoutError"} \
            or isinstance(exc, TimeoutError):
        return "timeout"
    if names & {"AuthenticationError", "PermissionDeniedError", "CredentialsError"} \
            or module.startswith("google.auth"):
        return "authentication_failed"
    if names & {"RateLimitError"}:
        return "rate_limited"
    if names & {"APIConnectionError", "InternalServerError", "ServiceUnavailableError", "OverloadedError"}:
        return "provider_unavailable"
    status = getattr(exc, "status_code", None)
    if isinstance(status, int) and status >= 500:
        return "provider_unavailable"
    if names & {"APIStatusError", "APIError", "AnthropicError"}:
        return "invalid_response"
    return "provider_unavailable"


class AnthropicVertexGateway:
    name = "vertex"

    def __init__(self, config: GatewayConfig, client_factory: Optional[ClientFactory] = None) -> None:
        if config.provider != "vertex" or not (config.model_id and config.gcp_project and config.gcp_region):
            raise GenerationError("configuration_error")
        self._model_id = config.model_id
        try:
            self._client = (client_factory or _default_client_factory)(config)
        except GenerationError:
            raise
        except Exception:  # noqa: BLE001 — SDK construction detail never reaches the client
            raise GenerationError("configuration_error") from None

    def __repr__(self) -> str:
        return "AnthropicVertexGateway()"

    def generate(self, request: ModelRequest) -> ModelResponse:
        try:
            message = self._client.messages.create(
                model=self._model_id,
                max_tokens=request.max_output_tokens,
                messages=[{"role": "user", "content": request.prompt}],
                timeout=request.timeout_seconds,
            )
        except GenerationError:
            raise
        except Exception as exc:  # noqa: BLE001
            raise GenerationError(_category_for(exc)) from None
        return self._to_response(message)

    def _to_response(self, message: Any) -> ModelResponse:
        if getattr(message, "stop_reason", None) == "max_tokens":
            raise GenerationError("invalid_response", ("[output_truncated] <response>",))
        blocks = getattr(message, "content", None)
        if not isinstance(blocks, (list, tuple)):
            raise GenerationError("invalid_response", ("[no_text_content] <response>",))
        texts = [b.text for b in blocks if getattr(b, "type", None) == "text" and isinstance(getattr(b, "text", None), str)]
        if not texts:
            raise GenerationError("invalid_response", ("[no_text_content] <response>",))
        usage = getattr(message, "usage", None)
        metadata: dict[str, Any] = {"gateway": self.name, "stop_reason": getattr(message, "stop_reason", None)}
        for key in ("input_tokens", "output_tokens"):
            value = getattr(usage, key, None)
            if isinstance(value, int):
                metadata[key] = value
        return ModelResponse("".join(texts), metadata)
