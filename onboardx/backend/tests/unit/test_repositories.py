"""Repository behaviour against a fresh SQLite database."""

AT = "2026-06-01T10:00:00Z"


def test_case_ids_are_sequential_and_zero_padded(make_case, repos):
    first, second = make_case(), make_case()
    assert (first, second) == ("OBX-000001", "OBX-000002")
    assert repos.cases.get(first)["state"] == "INITIATED"
    assert repos.cases.get("OBX-999999") is None


def test_prospect_token_lookup(repos, make_case):
    case_id = make_case()
    repos.cases.add_token("digest-1", case_id, AT)
    assert repos.cases.case_for_token("digest-1") == case_id
    assert repos.cases.case_for_token("nope") is None


def test_documents_latest_status_comes_from_reviews(repos, make_case):
    case_id = make_case()
    first = repos.documents.insert(case_id, "ID_PROOF", "pan_card.pdf", 3, "a" * 64, "PAN_CARD", True, 9800, [], AT)
    second = repos.documents.insert(case_id, "ID_PROOF", "passport.pdf", 3, "b" * 64, "PASSPORT", True, 9900, [], AT)
    repos.reviews.insert(first, "REJECTED", "DOC_EXPIRED", "analyst", AT)
    docs = repos.documents.list_for_case(case_id)
    assert [d["document_id"] for d in docs] == [first, second]
    assert docs[0]["status"] == "REJECTED" and docs[0]["rejection_reason"] == "DOC_EXPIRED"
    assert docs[1]["status"] == "UPLOADED"
    assert docs[1]["flags"] == [] and docs[1]["recognised"] is True
    assert repos.reviews.rejection_reasons() == ["DOC_EXPIRED"]


def test_checklists_watchlist_and_users(repos):
    nre = repos.checklists.current_version("NRE")
    assert nre["version"] == 1 and "PASSPORT" in nre["items"]
    new = repos.checklists.create_version("NRE", ["ID_PROOF", "PASSPORT"], AT)
    assert repos.checklists.current_version("NRE")["id"] == new["id"]
    assert new["version"] == 2
    assert len(repos.checklists.list_versions()) == 4
    entry = repos.watchlist.add("Fictional Person Name", "PEP", "SYNTHETIC", AT)
    assert entry["entry_id"] == "WL-0006"
    assert len(repos.watchlist.list()) == 6
    assert repos.users.get("admin")["role"] == "ADMIN"
    repos.users.create("analyst2", "hash", "KYC_ANALYST", AT)
    assert {u["username"] for u in repos.users.list()} >= {"analyst2", "admin"}


def test_transaction_rolls_back_on_error(repos, make_case):
    try:
        with repos.transaction():
            make_case()
            raise RuntimeError("boom")
    except RuntimeError:
        pass
    assert repos.cases.get("OBX-000001") is None
