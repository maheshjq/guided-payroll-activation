-- Synthetic demo staff users (api_contract.md). PBKDF2-HMAC-SHA256 with a per-user salt.
-- analyst/analyst123, compliance/compliance123, admin/admin123. Demo only; not for production.
INSERT INTO users (username, password_hash, role, created_at) VALUES
    ('analyst', 'pbkdf2_sha256$120000$6f6e626f617264782d64656d6f2d616e$cfa9aea7756510b7a09c38c4ddd957ed1b0e1ffee0aef6fa37ced15d48fab542', 'KYC_ANALYST', '2026-01-01T00:00:00Z'),
    ('compliance', 'pbkdf2_sha256$120000$6f6e626f617264782d64656d6f2d636f$aec9489a7477e2833874277e3c31732be51a407631e5a29aed1d8966b1fbf698', 'COMPLIANCE_OFFICER', '2026-01-01T00:00:00Z'),
    ('admin', 'pbkdf2_sha256$120000$6f6e626f617264782d64656d6f2d6164$d7eec81fbfe5fc141fe37186a5dab6efabf62f95778de0927399b8dafc8b1dff', 'ADMIN', '2026-01-01T00:00:00Z');
