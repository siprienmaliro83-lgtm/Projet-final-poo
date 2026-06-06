"""Configuration centrale de l'application."""

from __future__ import annotations

import os


BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    """Parametres de configuration partages par l'application."""

    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-change-me")
    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(
        BASE_DIR, "database", "notes.db"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

