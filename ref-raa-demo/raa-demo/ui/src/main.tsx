import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import { App } from './App';
import './styles.css';

// Created under GOV-001 AUTH-060. Mounts the RAA demo App. No service
// worker, no browser storage, no analytics: assurance values live only in
// React state for the session (CLAUDE.md §10 (d)).

const container = document.getElementById('root');
if (!container) {
  throw new Error('Root element #root not found');
}

createRoot(container).render(
  <StrictMode>
    <App />
  </StrictMode>,
);
