"""Initialisation des modeles et de SQLAlchemy."""

from __future__ import annotations

from flask_sqlalchemy import SQLAlchemy


db = SQLAlchemy()


def init_db() -> None:
    """Cree les tables si elles n'existent pas encore."""

    from models.eleve import Eleve  # noqa: F401
    from models.note import Note  # noqa: F401

    db.create_all()

