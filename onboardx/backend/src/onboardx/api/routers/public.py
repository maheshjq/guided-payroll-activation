"""Public endpoints: health, products, staff login, lead registration."""

from typing import Any

from fastapi import APIRouter, Body, Depends
from pydantic import BaseModel

from onboardx.api.deps import get_services
from onboardx.services import Services

router = APIRouter(prefix="/api")


class LoginBody(BaseModel):
    username: str
    password: str


class LeadBody(BaseModel):
    full_name: Any = None
    email: Any = None
    phone: Any = None
    date_of_birth: Any = None
    product: Any = None
    income_band: Any = None
    occupation_category: Any = None
    geography: Any = None


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/products")
def products(services: Services = Depends(get_services)) -> list[dict[str, Any]]:
    return services.leads.products()


@router.post("/auth/login")
def login(body: LoginBody, services: Services = Depends(get_services)) -> dict[str, str]:
    return services.auth.login(body.username, body.password)


@router.post("/leads", status_code=201)
def register_lead(body: LeadBody = Body(...), services: Services = Depends(get_services)) -> dict[str, Any]:
    return services.leads.register(body.model_dump())
