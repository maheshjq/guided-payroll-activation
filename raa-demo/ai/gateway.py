"""Provider-independent model gateway and the offline FakeGateway.

Newly written under ref-raa-demo GOV-001 AUTH-068.

The application depends only on the ModelGateway protocol. The Claude via
Vertex AI adapter (ai/anthropic_gateway.py) was added under AUTH-069 (Ph6);
live calls through it need Ph7's separate authorisation.
"""

from __future__ import annotations

import copy
import json
from typing import Callable, Optional, Protocol, Union

from ai.config import GatewayConfig
from ai.errors import GenerationError
from ai.models import ModelRequest, ModelResponse


class ModelGateway(Protocol):
    name: str

    def generate(self, request: ModelRequest) -> ModelResponse:
        """Return the model's raw text for the request, or raise GenerationError."""
        ...


Responder = Callable[[ModelRequest], Union[str, ModelResponse]]


class FakeGateway:
    """Deterministic, offline gateway. Makes no network call.

    Default behaviour: return the request's example layout re-labelled as
    ``layout_source: model``. Tests may instead pass a fixed raw string, a
    responder function, or a GenerationError category to raise.
    """

    name = "fake"

    def __init__(
        self,
        response: Union[None, str, Responder] = None,
        raise_category: Optional[str] = None,
    ) -> None:
        self._response = response
        self._raise_category = raise_category
        self.requests: list[ModelRequest] = []

    def generate(self, request: ModelRequest) -> ModelResponse:
        self.requests.append(request)
        if self._raise_category is not None:
            raise GenerationError(self._raise_category)
        if callable(self._response):
            out = self._response(request)
            return out if isinstance(out, ModelResponse) else ModelResponse(out, {"gateway": self.name})
        if isinstance(self._response, str):
            return ModelResponse(self._response, {"gateway": self.name})
        if request.example_layout is None:
            raise GenerationError("invalid_response")
        layout = copy.deepcopy(dict(request.example_layout))
        layout["meta"] = {**dict(layout.get("meta") or {}), "layout_source": "model"}
        return ModelResponse(json.dumps(layout), {"gateway": self.name})


def create_gateway(config: GatewayConfig) -> ModelGateway:
    """Fail closed: no provider configured means no gateway."""
    if config.provider == "fake":
        return FakeGateway()
    if config.provider == "vertex":
        # Imported here so the SDK-backed module loads only when selected (AUTH-069).
        from ai.anthropic_gateway import AnthropicVertexGateway

        return AnthropicVertexGateway(config)
    raise GenerationError("configuration_error")
