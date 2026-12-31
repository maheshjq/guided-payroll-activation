"""Wires every use case to one ServiceContext."""

from onboardx.repositories import Repositories
from onboardx.services.admin import AdminService
from onboardx.services.analyst import AnalystService
from onboardx.services.auth import AuthService
from onboardx.services.cases import CaseService
from onboardx.services.compliance import ComplianceService
from onboardx.services.context import ServiceContext
from onboardx.services.documents import DocumentService
from onboardx.services.leads import LeadService
from onboardx.services.ports import Clock, Security
from onboardx.services.reports import ReportService
from onboardx.services.submission import SubmissionService


class Services:
    def __init__(self, repos: Repositories, clock: Clock, security: Security) -> None:
        self.ctx = ServiceContext(repos, clock, security)
        self.auth = AuthService(self.ctx)
        self.leads = LeadService(self.ctx)
        self.cases = CaseService(self.ctx)
        self.documents = DocumentService(self.ctx)
        self.submission = SubmissionService(self.ctx)
        self.analyst = AnalystService(self.ctx)
        self.compliance = ComplianceService(self.ctx)
        self.admin = AdminService(self.ctx)
        self.reports = ReportService(self.ctx)
