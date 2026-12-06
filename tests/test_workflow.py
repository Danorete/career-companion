"""The Workflow setting: Guided (the default) or Maintain. Kept per database, separate from the user/developer version."""

from __future__ import annotations

import pytest

from companion import services, store
from companion.app import create_app
from companion.db import Database


def test_a_new_database_starts_in_guided(db):
    assert services.get_workflow(db) == "guided"


def test_maintain_is_saved_and_survives_a_restart(settings):
    first = Database(settings.db_path)
    services.set_workflow(first, "maintain")
    first.close()
    again = Database(settings.db_path)
    assert services.get_workflow(again) == "maintain"
    again.close()


def test_switching_back_to_guided_is_saved(db):
    services.set_workflow(db, "maintain")
    services.set_workflow(db, "guided")
    assert services.get_workflow(db) == "guided"


def test_an_unknown_workflow_is_refused_and_nothing_is_stored(db):
    with pytest.raises(store.RuleError):
        services.set_workflow(db, "admin")
    assert db.one("SELECT 1 FROM kv WHERE key='workflow'") is None


def test_an_unexpected_stored_value_reads_as_guided(db):
    db.run("INSERT INTO kv(key,value) VALUES('workflow','something-else')")
    assert services.get_workflow(db) == "guided"


def test_the_change_is_logged_without_user_content(db):
    services.set_workflow(db, "maintain")
    assert db.one("SELECT event, detail FROM activity WHERE event='workflow'") == {"event": "workflow", "detail": "maintain"}


def test_the_page_learns_the_workflow_at_start(client):
    assert client.get("/api/bootstrap").json()["workflow"] == "guided"


def test_the_page_can_switch_the_workflow(client):
    assert client.put("/api/settings/workflow", json={"workflow": "maintain"}).json() == {"workflow": "maintain"}
    assert client.get("/api/bootstrap").json()["workflow"] == "maintain"


@pytest.mark.parametrize("body", [{"workflow": "admin"}, {"workflow": ""}, {}, {"workflow": "maintain", "extra": 1}])
def test_the_api_refuses_anything_but_guided_or_maintain(client, body):
    assert client.put("/api/settings/workflow", json=body).status_code == 422
    assert client.get("/api/bootstrap").json()["workflow"] == "guided"


def test_switching_needs_a_signed_in_browser(anon):
    assert anon.put("/api/settings/workflow", json={"workflow": "maintain"}).status_code in (401, 403)


def test_workflow_does_not_touch_the_user_or_developer_version(settings, mock_ai):
    from dataclasses import replace
    from fastapi.testclient import TestClient

    from companion.security import COOKIE_NAME, CSRF_HEADER

    from .conftest import BASE

    app = create_app(replace(settings, ui_mode="dev"), ai_client=mock_ai)
    sid, csrf = app.state.security.new_session_for_tests()
    c = TestClient(app, base_url=BASE, headers={CSRF_HEADER: csrf, "origin": BASE})
    c.cookies.set(COOKIE_NAME, sid)
    c.put("/api/settings/workflow", json={"workflow": "maintain"})
    boot = c.get("/api/bootstrap").json()
    assert (boot["ui_mode"], boot["workflow"]) == ("dev", "maintain")
