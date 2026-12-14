"""Fail-closed configuration for the model gateway.

Newly written under ref-raa-demo GOV-001 AUTH-068; "vertex" provider added under AUTH-069.

  * No provider is active unless RAA_MODEL_PROVIDER names one explicitly.
  * Accepted providers: "fake" (FakeGateway, no network) and "vertex"
    (Claude via Vertex AI, AUTH-069). Any other value is a configuration
    error, never a fallback.
  * "vertex" requires RAA_MODEL_ID, RAA_GCP_PROJECT and RAA_GCP_REGION, all
    supplied by the environment. There is NO default for any of them
    (ref-raa-demo CLAUDE.md §10 (e)); a missing or malformed value fails closed. Task 16
    defaults do not apply.
  * Timeout, output-token and output-size limits are configurable within
    fixed bounds; out-of-range or malformed values are configuration errors.
  * repr() shows only the provider name and the limits, never the model,
    project or region values.
"""

from __future__ import annotations

import os
import re
from dataclasses import dataclass, field
from typing import Mapping, Optional

from ai.errors import GenerationError

ENV_PROVIDER = "RAA_MODEL_PROVIDER"
ENV_TIMEOUT = "RAA_MODEL_TIMEOUT_SECONDS"
ENV_MAX_TOKENS = "RAA_MODEL_MAX_OUTPUT_TOKENS"
ENV_MAX_BYTES = "RAA_MODEL_MAX_OUTPUT_BYTES"
ENV_MODEL_ID = "RAA_MODEL_ID"
ENV_GCP_PROJECT = "RAA_GCP_PROJECT"
ENV_GCP_REGION = "RAA_GCP_REGION"

SUPPORTED_PROVIDERS = frozenset({"fake", "vertex"})

DEFAULT_TIMEOUT_SECONDS = 30.0
DEFAULT_MAX_OUTPUT_TOKENS = 2048
DEFAULT_MAX_OUTPUT_BYTES = 16 * 1024

_BOUNDS = {
    ENV_TIMEOUT: (1.0, 120.0),
    ENV_MAX_TOKENS: (256, 8192),
    ENV_MAX_BYTES: (1024, 64 * 1024),
}

# Shape checks only: they constrain the character set, not the choice.
_SHAPES = {
    ENV_MODEL_ID: re.compile(r"^[A-Za-z0-9][A-Za-z0-9._@:-]{0,127}$"),
    # Project ID, or a numeric project number (ref-raa-demo GOV-001 AUTH-072, PCR-040).
    ENV_GCP_PROJECT: re.compile(r"^(?:[a-z][a-z0-9-]{4,61}[a-z0-9]|[0-9]{6,20})$"),
    ENV_GCP_REGION: re.compile(r"^[a-z][a-z0-9-]{1,39}$"),
}


@dataclass(frozen=True)
class GatewayConfig:
    provider: Optional[str]
    timeout_seconds: float = DEFAULT_TIMEOUT_SECONDS
    max_output_tokens: int = DEFAULT_MAX_OUTPUT_TOKENS
    max_output_bytes: int = DEFAULT_MAX_OUTPUT_BYTES
    # Vertex settings: environment-supplied only, never shown by repr.
    model_id: Optional[str] = field(default=None, repr=False)
    gcp_project: Optional[str] = field(default=None, repr=False)
    gcp_region: Optional[str] = field(default=None, repr=False)

    @property
    def enabled(self) -> bool:
        return self.provider is not None

    def __repr__(self) -> str:
        return (
            f"GatewayConfig(provider={self.provider!r}, timeout_seconds={self.timeout_seconds}, "
            f"max_output_tokens={self.max_output_tokens}, max_output_bytes={self.max_output_bytes})"
        )


def _number(env: Mapping[str, str], name: str, default: float, as_int: bool) -> float:
    raw = env.get(name)
    if raw is None or raw.strip() == "":
        return default
    try:
        value = int(raw) if as_int else float(raw)
    except ValueError:
        raise GenerationError("configuration_error") from None
    low, high = _BOUNDS[name]
    if not (low <= value <= high):
        raise GenerationError("configuration_error")
    return value


def _required(env: Mapping[str, str], name: str) -> str:
    value = (env.get(name) or "").strip()
    if not _SHAPES[name].match(value):
        raise GenerationError("configuration_error")
    return value


def load_config(env: Optional[Mapping[str, str]] = None) -> GatewayConfig:
    """Read configuration. Never raises for an absent provider: it returns a
    disabled config, and creating a gateway from it then fails closed."""
    env = os.environ if env is None else env
    raw = (env.get(ENV_PROVIDER) or "").strip().lower()
    provider: Optional[str]
    if raw == "":
        provider = None
    elif raw in SUPPORTED_PROVIDERS:
        provider = raw
    else:
        raise GenerationError("configuration_error")
    vertex = {}
    if provider == "vertex":
        vertex = {
            "model_id": _required(env, ENV_MODEL_ID),
            "gcp_project": _required(env, ENV_GCP_PROJECT),
            "gcp_region": _required(env, ENV_GCP_REGION),
        }
    return GatewayConfig(
        provider=provider,
        timeout_seconds=float(_number(env, ENV_TIMEOUT, DEFAULT_TIMEOUT_SECONDS, as_int=False)),
        max_output_tokens=int(_number(env, ENV_MAX_TOKENS, DEFAULT_MAX_OUTPUT_TOKENS, as_int=True)),
        max_output_bytes=int(_number(env, ENV_MAX_BYTES, DEFAULT_MAX_OUTPUT_BYTES, as_int=True)),
        **vertex,
    )
