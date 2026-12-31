-- OnboardX schema. Migrations are append-only (NFR-05): never edit an applied file, add a new one.
-- Append-only tables (NFR-02) carry triggers that abort UPDATE and DELETE.

CREATE TABLE users (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    username      TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    role          TEXT NOT NULL CHECK (role IN ('KYC_ANALYST', 'COMPLIANCE_OFFICER', 'ADMIN')),
    created_at    TEXT NOT NULL
);

CREATE TABLE staff_sessions (
    token_digest TEXT PRIMARY KEY,
    username     TEXT NOT NULL REFERENCES users (username),
    role         TEXT NOT NULL,
    created_at   TEXT NOT NULL
);

CREATE TABLE checklist_versions (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    product    TEXT NOT NULL CHECK (product IN ('SAVINGS', 'CURRENT', 'NRE')),
    version    INTEGER NOT NULL,
    created_at TEXT NOT NULL,
    UNIQUE (product, version)
);

CREATE TABLE checklist_items (
    checklist_version_id INTEGER NOT NULL REFERENCES checklist_versions (id),
    position             INTEGER NOT NULL,
    item                 TEXT NOT NULL,
    PRIMARY KEY (checklist_version_id, position),
    UNIQUE (checklist_version_id, item)
);

CREATE TABLE rule_versions (
    version_id   TEXT PRIMARY KEY,
    name         TEXT NOT NULL,
    status       TEXT NOT NULL CHECK (status IN ('DRAFT', 'PUBLISHED')),
    low_max      INTEGER NOT NULL CHECK (typeof(low_max) = 'integer'),
    medium_max   INTEGER NOT NULL CHECK (typeof(medium_max) = 'integer' AND medium_max > low_max),
    points_json  TEXT NOT NULL,
    created_at   TEXT NOT NULL,
    published_at TEXT
);

CREATE TABLE watchlist_entries (
    entry_id  TEXT PRIMARY KEY,
    full_name TEXT NOT NULL,
    list_type TEXT NOT NULL CHECK (list_type IN ('SANCTIONS', 'PEP')),
    source    TEXT NOT NULL,
    added_at  TEXT NOT NULL
);

CREATE TABLE cases (
    case_id              TEXT PRIMARY KEY,
    seq                  INTEGER NOT NULL UNIQUE,
    product              TEXT NOT NULL,
    checklist_version_id INTEGER NOT NULL REFERENCES checklist_versions (id),
    state                TEXT NOT NULL CHECK (state IN ('INITIATED', 'DOCS_SUBMITTED', 'SCREENED', 'CLASSIFIED',
                                                         'MANUAL_REVIEW', 'APPROVED', 'REJECTED')),
    risk_band            TEXT CHECK (risk_band IN ('LOW', 'MEDIUM', 'HIGH')),
    full_name            TEXT NOT NULL,
    email                TEXT NOT NULL,
    phone                TEXT NOT NULL,
    date_of_birth        TEXT NOT NULL,
    income_band          TEXT NOT NULL,
    occupation_category  TEXT NOT NULL,
    geography            TEXT NOT NULL,
    created_at           TEXT NOT NULL,
    updated_at           TEXT NOT NULL
);

CREATE TABLE prospect_tokens (
    token_digest TEXT PRIMARY KEY,
    case_id      TEXT NOT NULL REFERENCES cases (case_id),
    created_at   TEXT NOT NULL
);

CREATE TABLE documents (
    document_id    INTEGER PRIMARY KEY AUTOINCREMENT,
    case_id        TEXT NOT NULL REFERENCES cases (case_id),
    checklist_item TEXT NOT NULL,
    filename       TEXT NOT NULL,
    size_bytes     INTEGER NOT NULL CHECK (size_bytes >= 0),
    sha256         TEXT NOT NULL,
    document_type  TEXT NOT NULL,
    recognised     INTEGER NOT NULL CHECK (recognised IN (0, 1)),
    confidence_bp  INTEGER NOT NULL CHECK (typeof(confidence_bp) = 'integer' AND confidence_bp BETWEEN 0 AND 10000),
    flags_json     TEXT NOT NULL,
    uploaded_at    TEXT NOT NULL
);

CREATE TABLE document_reviews (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    document_id INTEGER NOT NULL REFERENCES documents (document_id),
    decision    TEXT NOT NULL CHECK (decision IN ('VERIFIED', 'REJECTED')),
    reason_code TEXT,
    actor       TEXT NOT NULL,
    reviewed_at TEXT NOT NULL,
    CHECK (decision = 'VERIFIED' OR reason_code IS NOT NULL)
);

CREATE TABLE screening_results (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    case_id        TEXT NOT NULL REFERENCES cases (case_id),
    watchlist_size INTEGER NOT NULL,
    hits_json      TEXT NOT NULL,
    screened_at    TEXT NOT NULL
);

CREATE TABLE risk_classifications (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    case_id        TEXT NOT NULL UNIQUE REFERENCES cases (case_id),
    rule_version   TEXT NOT NULL REFERENCES rule_versions (version_id),
    age_years      INTEGER NOT NULL,
    breakdown_json TEXT NOT NULL,
    score          INTEGER NOT NULL CHECK (typeof(score) = 'integer'),
    band           TEXT NOT NULL CHECK (band IN ('LOW', 'MEDIUM', 'HIGH')),
    classified_at  TEXT NOT NULL
);

CREATE TABLE decisions (
    id                INTEGER PRIMARY KEY AUTOINCREMENT,
    case_id           TEXT NOT NULL REFERENCES cases (case_id),
    outcome           TEXT NOT NULL CHECK (outcome IN ('APPROVED', 'REJECTED', 'MANUAL_REVIEW')),
    reason_codes_json TEXT NOT NULL,
    rule_version      TEXT,
    actor             TEXT NOT NULL,
    decided_at        TEXT NOT NULL
);

CREATE TABLE overrides (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    case_id     TEXT NOT NULL REFERENCES cases (case_id),
    actor       TEXT NOT NULL,
    decision    TEXT NOT NULL CHECK (decision IN ('APPROVE', 'REJECT')),
    from_state  TEXT NOT NULL,
    to_state    TEXT NOT NULL,
    reason_code TEXT NOT NULL,
    comment     TEXT NOT NULL CHECK (length(comment) BETWEEN 10 AND 500),
    created_at  TEXT NOT NULL
);

CREATE TABLE risk_band_overrides (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    case_id       TEXT NOT NULL REFERENCES cases (case_id),
    actor         TEXT NOT NULL,
    previous_band TEXT NOT NULL,
    new_band      TEXT NOT NULL CHECK (new_band IN ('LOW', 'MEDIUM', 'HIGH')),
    reason_code   TEXT NOT NULL,
    comment       TEXT NOT NULL CHECK (length(comment) BETWEEN 10 AND 500),
    created_at    TEXT NOT NULL
);

CREATE TABLE accounts (
    account_number TEXT PRIMARY KEY,
    seq            INTEGER NOT NULL UNIQUE,
    case_id        TEXT NOT NULL UNIQUE REFERENCES cases (case_id),
    product        TEXT NOT NULL,
    created_at     TEXT NOT NULL
);

CREATE TABLE notifications (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    case_id    TEXT NOT NULL REFERENCES cases (case_id),
    channel    TEXT NOT NULL CHECK (channel IN ('EMAIL', 'SMS')),
    template   TEXT NOT NULL,
    state      TEXT NOT NULL,
    created_at TEXT NOT NULL
);

CREATE TABLE queries (
    query_id   INTEGER PRIMARY KEY AUTOINCREMENT,
    case_id    TEXT NOT NULL REFERENCES cases (case_id),
    actor      TEXT NOT NULL,
    message    TEXT NOT NULL CHECK (length(message) BETWEEN 1 AND 500),
    created_at TEXT NOT NULL
);

CREATE TABLE timeline_events (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    case_id    TEXT NOT NULL REFERENCES cases (case_id),
    event      TEXT NOT NULL,
    from_state TEXT,
    to_state   TEXT,
    actor      TEXT NOT NULL,
    detail     TEXT,
    at         TEXT NOT NULL
);

CREATE INDEX idx_documents_case ON documents (case_id, checklist_item, document_id);
CREATE INDEX idx_reviews_document ON document_reviews (document_id, id);
CREATE INDEX idx_timeline_case ON timeline_events (case_id, id);
CREATE INDEX idx_notifications_case ON notifications (case_id, id);
CREATE INDEX idx_decisions_case ON decisions (case_id, id);

-- Append-only enforcement (NFR-02, NFR-05).
CREATE TRIGGER checklist_versions_no_update BEFORE UPDATE ON checklist_versions BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: checklist_versions'); END;
CREATE TRIGGER checklist_versions_no_delete BEFORE DELETE ON checklist_versions BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: checklist_versions'); END;
CREATE TRIGGER checklist_items_no_update BEFORE UPDATE ON checklist_items BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: checklist_items'); END;
CREATE TRIGGER checklist_items_no_delete BEFORE DELETE ON checklist_items BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: checklist_items'); END;
CREATE TRIGGER watchlist_entries_no_update BEFORE UPDATE ON watchlist_entries BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: watchlist_entries'); END;
CREATE TRIGGER watchlist_entries_no_delete BEFORE DELETE ON watchlist_entries BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: watchlist_entries'); END;
CREATE TRIGGER documents_no_update BEFORE UPDATE ON documents BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: documents'); END;
CREATE TRIGGER documents_no_delete BEFORE DELETE ON documents BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: documents'); END;
CREATE TRIGGER document_reviews_no_update BEFORE UPDATE ON document_reviews BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: document_reviews'); END;
CREATE TRIGGER document_reviews_no_delete BEFORE DELETE ON document_reviews BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: document_reviews'); END;
CREATE TRIGGER screening_results_no_update BEFORE UPDATE ON screening_results BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: screening_results'); END;
CREATE TRIGGER screening_results_no_delete BEFORE DELETE ON screening_results BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: screening_results'); END;
CREATE TRIGGER risk_classifications_no_update BEFORE UPDATE ON risk_classifications BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: risk_classifications'); END;
CREATE TRIGGER risk_classifications_no_delete BEFORE DELETE ON risk_classifications BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: risk_classifications'); END;
CREATE TRIGGER decisions_no_update BEFORE UPDATE ON decisions BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: decisions'); END;
CREATE TRIGGER decisions_no_delete BEFORE DELETE ON decisions BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: decisions'); END;
CREATE TRIGGER overrides_no_update BEFORE UPDATE ON overrides BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: overrides'); END;
CREATE TRIGGER overrides_no_delete BEFORE DELETE ON overrides BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: overrides'); END;
CREATE TRIGGER risk_band_overrides_no_update BEFORE UPDATE ON risk_band_overrides BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: risk_band_overrides'); END;
CREATE TRIGGER risk_band_overrides_no_delete BEFORE DELETE ON risk_band_overrides BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: risk_band_overrides'); END;
CREATE TRIGGER accounts_no_update BEFORE UPDATE ON accounts BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: accounts'); END;
CREATE TRIGGER accounts_no_delete BEFORE DELETE ON accounts BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: accounts'); END;
CREATE TRIGGER notifications_no_update BEFORE UPDATE ON notifications BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: notifications'); END;
CREATE TRIGGER notifications_no_delete BEFORE DELETE ON notifications BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: notifications'); END;
CREATE TRIGGER queries_no_update BEFORE UPDATE ON queries BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: queries'); END;
CREATE TRIGGER queries_no_delete BEFORE DELETE ON queries BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: queries'); END;
CREATE TRIGGER timeline_events_no_update BEFORE UPDATE ON timeline_events BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: timeline_events'); END;
CREATE TRIGGER timeline_events_no_delete BEFORE DELETE ON timeline_events BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: timeline_events'); END;

-- Published rule versions are immutable (AC-06.5, NFR-08).
CREATE TRIGGER rule_versions_published_immutable BEFORE UPDATE ON rule_versions WHEN OLD.status = 'PUBLISHED'
BEGIN SELECT RAISE(ABORT, 'RULE_VERSION_IMMUTABLE'); END;
CREATE TRIGGER rule_versions_published_no_delete BEFORE DELETE ON rule_versions WHEN OLD.status = 'PUBLISHED'
BEGIN SELECT RAISE(ABORT, 'RULE_VERSION_IMMUTABLE'); END;

-- Cases: never deleted; terminal cases never modified (NFR-08); only lifecycle edges allowed (AC-04).
CREATE TRIGGER cases_no_delete BEFORE DELETE ON cases BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: cases'); END;
CREATE TRIGGER cases_terminal_immutable BEFORE UPDATE ON cases WHEN OLD.state IN ('APPROVED', 'REJECTED')
BEGIN SELECT RAISE(ABORT, 'CASE_IMMUTABLE'); END;
CREATE TRIGGER cases_valid_transition BEFORE UPDATE OF state ON cases
WHEN NEW.state <> OLD.state AND (OLD.state || '>' || NEW.state) NOT IN (
    'INITIATED>DOCS_SUBMITTED', 'DOCS_SUBMITTED>SCREENED', 'SCREENED>CLASSIFIED',
    'CLASSIFIED>APPROVED', 'CLASSIFIED>MANUAL_REVIEW', 'CLASSIFIED>REJECTED',
    'MANUAL_REVIEW>APPROVED', 'MANUAL_REVIEW>REJECTED')
BEGIN SELECT RAISE(ABORT, 'INVALID_ONBOARDING_STATE'); END;
CREATE TRIGGER cases_identity_immutable BEFORE UPDATE OF case_id, seq, product, checklist_version_id, full_name, email,
    phone, date_of_birth, income_band, occupation_category, geography, created_at ON cases
BEGIN SELECT RAISE(ABORT, 'CASE_IMMUTABLE'); END;

-- Risk band (NFR-08): the first band must equal the recorded classification; any later change
-- must be matched by the most recent risk_band_overrides audit row for the case.
CREATE TRIGGER cases_band_initial_from_classification BEFORE UPDATE OF risk_band ON cases
WHEN OLD.risk_band IS NULL AND NEW.risk_band IS NOT NULL AND NOT EXISTS (
    SELECT 1 FROM risk_classifications rc WHERE rc.case_id = NEW.case_id AND rc.band = NEW.risk_band)
BEGIN SELECT RAISE(ABORT, 'BAND_OVERRIDE_REQUIRED'); END;
CREATE TRIGGER cases_band_change_requires_override BEFORE UPDATE OF risk_band ON cases
WHEN OLD.risk_band IS NOT NULL AND NEW.risk_band IS NOT OLD.risk_band AND NOT EXISTS (
    SELECT 1 FROM risk_band_overrides o
    WHERE o.case_id = NEW.case_id AND o.previous_band = OLD.risk_band AND o.new_band = NEW.risk_band
      AND o.id = (SELECT MAX(id) FROM risk_band_overrides WHERE case_id = NEW.case_id))
BEGIN SELECT RAISE(ABORT, 'BAND_OVERRIDE_REQUIRED'); END;
