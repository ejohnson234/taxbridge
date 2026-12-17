from contextlib import contextmanager

import pytest
from fastapi.testclient import TestClient

import api


@pytest.fixture
def client(monkeypatch):
    with api.engine.connect() as conn:
        tx = conn.begin()

        class Transaction:
            @contextmanager
            def begin(self):
                with conn.begin_nested():
                    yield conn

            connect = begin

        monkeypatch.setattr(api, "engine", Transaction())
        with TestClient(api.app) as client:
            yield client, conn
        tx.rollback()
