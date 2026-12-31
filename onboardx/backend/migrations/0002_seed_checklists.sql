-- Version 1 checklists per product (app_spec.md section 3).
INSERT INTO checklist_versions (id, product, version, created_at) VALUES
    (1, 'SAVINGS', 1, '2026-01-01T00:00:00Z'),
    (2, 'CURRENT', 1, '2026-01-01T00:00:00Z'),
    (3, 'NRE', 1, '2026-01-01T00:00:00Z');

INSERT INTO checklist_items (checklist_version_id, position, item) VALUES
    (1, 1, 'ID_PROOF'), (1, 2, 'ADDRESS_PROOF'), (1, 3, 'PHOTOGRAPH'),
    (2, 1, 'ID_PROOF'), (2, 2, 'ADDRESS_PROOF'), (2, 3, 'PHOTOGRAPH'), (2, 4, 'BUSINESS_PROOF'),
    (3, 1, 'ID_PROOF'), (3, 2, 'ADDRESS_PROOF'), (3, 3, 'PHOTOGRAPH'), (3, 4, 'PASSPORT'),
    (3, 5, 'OVERSEAS_ADDRESS_PROOF');
