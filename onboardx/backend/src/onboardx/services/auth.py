"""Staff login and token resolution. Tokens are stored only as digests."""

from onboardx.domain.actor import Actor, Role
from onboardx.domain.errors import UnauthenticatedError
from onboardx.services.context import ServiceContext

PROSPECT_ACTOR = "prospect"


class AuthService:
    def __init__(self, ctx: ServiceContext) -> None:
        self.ctx = ctx

    def login(self, username: str, password: str) -> dict[str, str]:
        user = self.ctx.repos.users.get(username)
        if user is None or not self.ctx.security.verify_password(password, user["password_hash"]):
            raise UnauthenticatedError("Invalid username or password")
        token = self.ctx.security.new_token()
        with self.ctx.repos.transaction():
            self.ctx.repos.users.create_session(
                self.ctx.security.token_digest(token), username, user["role"], self.ctx.now_iso()
            )
        return {"token": token, "role": user["role"], "username": username}

    def resolve(self, token: str) -> Actor | None:
        digest = self.ctx.security.token_digest(token)
        session = self.ctx.repos.users.session_for(digest)
        if session is not None:
            return Actor(session["username"], Role(session["role"]))
        case_id = self.ctx.repos.cases.case_for_token(digest)
        if case_id is not None:
            return Actor(PROSPECT_ACTOR, Role.PROSPECT, case_id)
        return None
