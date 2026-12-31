"""Admin console: checklists, rule versions, watchlist and staff users."""

import re
from typing import Any

from onboardx.domain.actor import STAFF_ROLES
from onboardx.domain.checklist import ACCEPTED_TYPES, CHECKLIST_ITEMS
from onboardx.domain.errors import NotFoundError, ValidationError
from onboardx.domain.risk_rules import ensure_editable, validate_rule_values
from onboardx.domain.screening import LIST_TYPES
from onboardx.domain.validation import PRODUCTS
from onboardx.repositories.rules import to_rule
from onboardx.services.context import ServiceContext

USERNAME = re.compile(r"^[a-z0-9_.-]{3,32}$")
RULE_FIELDS = ("version_id", "name", "status", "low_max", "medium_max", "points", "created_at", "published_at")


def _checklist(version: dict) -> dict[str, Any]:
    return {
        "checklist_version_id": version["id"],
        "product": version["product"],
        "version": version["version"],
        "items": [{"item": i, "accepted_types": list(ACCEPTED_TYPES.get(i, ()))} for i in version["items"]],
        "created_at": version["created_at"],
    }


class AdminService:
    def __init__(self, ctx: ServiceContext) -> None:
        self.ctx = ctx

    # Checklists -------------------------------------------------------------------------------
    def list_checklists(self) -> list[dict[str, Any]]:
        return [_checklist(v) for v in self.ctx.repos.checklists.list_versions()]

    def create_checklist(self, product: Any, items: Any) -> dict[str, Any]:
        errors = {}
        if product not in PRODUCTS:
            errors["product"] = "must be one of " + ", ".join(PRODUCTS)
        if not isinstance(items, list) or not items or len(set(items)) != len(items) or not all(
            i in CHECKLIST_ITEMS for i in items
        ):
            errors["items"] = "must be a non-empty list of distinct items from " + ", ".join(CHECKLIST_ITEMS)
        if errors:
            raise ValidationError.for_fields(errors)
        with self.ctx.repos.transaction():
            version = self.ctx.repos.checklists.create_version(product, list(items), self.ctx.now_iso())
        return _checklist(version)

    # Rule versions ----------------------------------------------------------------------------
    def list_rule_versions(self) -> list[dict[str, Any]]:
        return [{k: r[k] for k in RULE_FIELDS} for r in self.ctx.repos.rules.list()]

    def _rule(self, version_id: str) -> dict[str, Any]:
        row = self.ctx.repos.rules.get(version_id)
        if row is None:
            raise NotFoundError(f"Rule version {version_id} not found")
        return {k: row[k] for k in RULE_FIELDS}

    def create_rule_draft(self, name: Any) -> dict[str, Any]:
        if not isinstance(name, str) or not 1 <= len(name.strip()) <= 100:
            raise ValidationError.for_fields({"name": "must be 1 to 100 characters"})
        repos = self.ctx.repos
        with repos.transaction():
            active = repos.rules.active()
            version_id = repos.rules.create_draft(
                name.strip(), active["low_max"], active["medium_max"], active["points"], self.ctx.now_iso()
            )
        return self._rule(version_id)

    def update_rule_draft(self, version_id: str, low_max: Any, medium_max: Any, points: Any) -> dict[str, Any]:
        repos = self.ctx.repos
        with repos.transaction():
            current = repos.rules.get(version_id)
            if current is None:
                raise NotFoundError(f"Rule version {version_id} not found")
            ensure_editable(to_rule(current))
            validate_rule_values(low_max, medium_max, points)
            repos.rules.update_draft(version_id, low_max, medium_max, points)
        return self._rule(version_id)

    def publish_rule(self, version_id: str) -> dict[str, Any]:
        with self.ctx.repos.transaction():
            self.ctx.repos.rules.publish(version_id, self.ctx.now_iso())
        return self._rule(version_id)

    # Watchlist --------------------------------------------------------------------------------
    def list_watchlist(self) -> list[dict[str, Any]]:
        return self.ctx.repos.watchlist.list()

    def add_watchlist_entry(self, full_name: Any, list_type: Any, source: Any) -> dict[str, Any]:
        errors = {}
        if not isinstance(full_name, str) or not 2 <= len(full_name.strip()) <= 100:
            errors["full_name"] = "must be 2 to 100 characters"
        if list_type not in LIST_TYPES:
            errors["list_type"] = "must be one of " + ", ".join(LIST_TYPES)
        if not isinstance(source, str) or not source.strip():
            errors["source"] = "is required"
        if errors:
            raise ValidationError.for_fields(errors)
        with self.ctx.repos.transaction():
            return self.ctx.repos.watchlist.add(full_name.strip(), list_type, source.strip(), self.ctx.now_iso())

    # Users ------------------------------------------------------------------------------------
    def list_users(self) -> list[dict[str, Any]]:
        return self.ctx.repos.users.list()

    def create_user(self, username: Any, password: Any, role: Any) -> dict[str, Any]:
        errors = {}
        if not isinstance(username, str) or not USERNAME.match(username):
            errors["username"] = "must be 3 to 32 lower-case letters, digits, dot, dash or underscore"
        elif self.ctx.repos.users.get(username) is not None:
            errors["username"] = "already exists"
        if not isinstance(password, str) or len(password) < 8:
            errors["password"] = "must be at least 8 characters"
        if role not in STAFF_ROLES:
            errors["role"] = "must be one of " + ", ".join(STAFF_ROLES)
        if errors:
            raise ValidationError.for_fields(errors)
        at = self.ctx.now_iso()
        with self.ctx.repos.transaction():
            self.ctx.repos.users.create(username, self.ctx.security.hash_password(password), role, at)
        return {"username": username, "role": role, "created_at": at}
