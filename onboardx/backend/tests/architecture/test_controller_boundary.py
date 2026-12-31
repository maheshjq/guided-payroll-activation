"""NFR-04: every non-public endpoint sits behind the authentication dependency."""

from fastapi.routing import APIRoute

from onboardx.api.deps import current_actor
from onboardx.api.routers import admin, cases, public, staff

PUBLIC = {("GET", "/api/health"), ("GET", "/api/products"), ("POST", "/api/auth/login"), ("POST", "/api/leads")}


def depends_on(dependant, target) -> bool:
    return any(d.call is target or depends_on(d, target) for d in dependant.dependencies)


def test_arch_every_private_route_requires_an_authenticated_actor():
    routes = [r for m in (public, cases, staff, admin) for r in m.router.routes if isinstance(r, APIRoute)]
    assert len(routes) >= 25
    for route in routes:
        for method in route.methods:
            key = (method, route.path)
            if key in PUBLIC:
                assert not depends_on(route.dependant, current_actor), key
            else:
                assert depends_on(route.dependant, current_actor), key


def test_arch_services_never_see_tokens():
    import inspect

    from onboardx import services

    for name in ("analyst", "compliance", "documents", "submission", "admin"):
        module = getattr(services, name, None) or __import__(f"onboardx.services.{name}", fromlist=["x"])
        source = inspect.getsource(module)
        assert "Authorization" not in source and "Bearer" not in source, name
