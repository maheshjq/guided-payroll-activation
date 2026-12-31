import { BrowserRouter, Route, Routes } from 'react-router-dom';
import { AuthProvider } from './auth/AuthContext';
import { RequireArea } from './auth/RequireArea';
import { NavBar } from './components/NavBar';
import { RouteFocus } from './components/RouteFocus';
import { AdminConsole } from './pages/AdminConsole';
import { AnalystCaseDetail, AnalystWorkbench } from './pages/AnalystWorkbench';
import { ComplianceCaseDetail, ComplianceQueue } from './pages/Compliance';
import { Landing } from './pages/Landing';
import { NotFound } from './pages/NotFound';
import { ProspectCase } from './pages/ProspectCase';
import { RegisterLead } from './pages/RegisterLead';
import { Reports } from './pages/Reports';
import { StaffLogin } from './pages/StaffLogin';

export function AppRoutes() {
  return (
    <Routes>
      <Route path="/" element={<Landing />} />
      <Route path="/apply" element={<RegisterLead />} />
      <Route path="/login" element={<StaffLogin />} />
      <Route path="/case" element={<RequireArea area="prospect"><ProspectCase /></RequireArea>} />
      <Route path="/analyst" element={<RequireArea area="analyst"><AnalystWorkbench /></RequireArea>} />
      <Route path="/analyst/cases/:caseId" element={<RequireArea area="analyst"><AnalystCaseDetail /></RequireArea>} />
      <Route path="/compliance" element={<RequireArea area="compliance"><ComplianceQueue /></RequireArea>} />
      <Route
        path="/compliance/cases/:caseId"
        element={<RequireArea area="compliance"><ComplianceCaseDetail /></RequireArea>}
      />
      <Route path="/admin" element={<RequireArea area="admin"><AdminConsole /></RequireArea>} />
      <Route path="/reports" element={<RequireArea area="reports"><Reports /></RequireArea>} />
      <Route path="*" element={<NotFound />} />
    </Routes>
  );
}

export function App() {
  return (
    <AuthProvider>
      <BrowserRouter>
        <a href="#main" className="skip-link">
          Skip to content
        </a>
        <RouteFocus />
        <NavBar />
        <main id="main" className="container" tabIndex={-1}>
          <AppRoutes />
        </main>
      </BrowserRouter>
    </AuthProvider>
  );
}
