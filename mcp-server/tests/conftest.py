"""Shared test setup: a temporary copy of the fake learner, and a fixed 'today'."""

import shutil
from datetime import date
from pathlib import Path

import pytest

from tutor_server import storage

SAMPLE = Path(__file__).resolve().parents[1] / "sample-data"
FIXED_TODAY = date(2026, 12, 23)


@pytest.fixture
def learner(tmp_path, monkeypatch):
    """A temporary copy of sample-data/, set as the data folder. The real sample is never changed."""
    folder = tmp_path / "learner"
    shutil.copytree(SAMPLE, folder)
    monkeypatch.setenv(storage.DATA_ENV, str(folder))
    monkeypatch.setattr(storage, "today", lambda: FIXED_TODAY)
    return folder
