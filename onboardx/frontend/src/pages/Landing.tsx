import { Link } from 'react-router-dom';
import { useAuth } from '../auth/AuthContext';

export function Landing() {
  const { prospect } = useAuth();
  return (
    <section className="hero" data-testid="landing">
      <h1>Open your account in under an hour</h1>
      <p className="lead">
        OnboardX takes you from application to account number online: register, upload your KYC documents, and track every
        step of the review.
      </p>
      <div className="hero-actions">
        <Link className="btn btn-primary" to="/apply" data-testid="apply-link">
          Apply now
        </Link>
        {prospect && (
          <Link className="btn" to="/case">
            Track my application
          </Link>
        )}
        <Link className="btn" to="/login">
          Staff login
        </Link>
      </div>
      <ol className="steps">
        <li>
          <h2>Register</h2>
          <p>Tell us who you are and which product you want: Savings, Current or NRE.</p>
        </li>
        <li>
          <h2>Upload</h2>
          <p>Upload each document on your checklist and see straight away whether it was recognised.</p>
        </li>
        <li>
          <h2>Track</h2>
          <p>Follow screening, risk review and approval, and receive your account number.</p>
        </li>
      </ol>
      <p className="muted small">Demonstration system. Use synthetic data only.</p>
    </section>
  );
}
