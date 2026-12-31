"""Request dependencies: per-request services and the authentication boundary (NFR-04)."""

from collections.abc import Callable, Iterator

from fastapi import Depends, Request

from onboardx.domain.actor import STAFF_ROLES, Actor, Role
from onboardx.domain.errors import ForbiddenError, UnauthenticatedError
from onboardx.infra import security
from onboardx.infra.db import connect
from onboardx.infra.logging_setup import case_id_var
from onboardx.repositories import Repositories
from onboardx.services import Services


def get_services(request: Request) -> Iterator[Services]:
    conn = connect(request.app.state.settings.db_path)
    try:
        yield Services(Repositories(conn), request.app.state.clock, security)
    finally:
        conn.close()


def current_actor(request: Request, services: Services = Depends(get_services)) -> Actor:
    header = request.headers.get("Authorization", "")
    scheme, _, token = header.partition(" ")
    if scheme.lower() != "bearer" or not token.strip():
        raise UnauthenticatedError("Missing bearer token")
    actor = services.auth.resolve(token.strip())
    if actor is None:
        raise UnauthenticatedError("Invalid or expired token")
    return actor


def require_role(*roles: Role) -> Callable[..., Actor]:
    """Dependency factory: the caller must hold one of the given roles."""

    def _check(actor: Actor = Depends(current_actor)) -> Actor:
        if actor.role not in roles:
            raise ForbiddenError(f"Role {actor.role} may not perform this action")
        return actor

    return _check


def _bind_case(case_id: str) -> None:
    case_id_var.set(case_id)


def case_reader(case_id: str, actor: Actor = Depends(current_actor)) -> Actor:
    """Any staff role, or the prospect who owns this case."""
    _bind_case(case_id)
    if actor.role in STAFF_ROLES:
        return actor
    if actor.role == Role.PROSPECT and actor.case_id == case_id:
        return actor
    raise ForbiddenError("This token cannot access this case")


def case_owner(case_id: str, actor: Actor = Depends(current_actor)) -> Actor:
    """Only the prospect who owns this case."""
    _bind_case(case_id)
    if actor.role == Role.PROSPECT and actor.case_id == case_id:
        return actor
    raise ForbiddenError("Only the case's prospect can do this")
