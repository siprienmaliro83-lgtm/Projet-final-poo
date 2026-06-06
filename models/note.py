"""Modele SQLAlchemy de la note d'un eleve."""

from __future__ import annotations

from models import db
from models.exceptions import NoteInvalideException


class Note(db.Model):
    """Represente une note appartenant a un eleve."""

    __tablename__ = "note"

    id = db.Column(db.Integer, primary_key=True)
    matiere = db.Column(db.String(120), nullable=False)
    valeur = db.Column(db.Float, nullable=False)
    eleve_id = db.Column(
        db.Integer, db.ForeignKey("eleve.id", ondelete="CASCADE"), nullable=False
    )

    def __init__(self, matiere: str, valeur: float, eleve_id: int):
        self.matiere = matiere
        self.valeur = self.valider_note(valeur)
        self.eleve_id = eleve_id

    @staticmethod
    def valider_note(valeur: float) -> float:
        """Verifie que la note est bien entre 0 et 20."""

        if valeur < 0 or valeur > 20:
            raise NoteInvalideException(
                "La note doit etre comprise entre 0 et 20."
            )
        return float(valeur)

