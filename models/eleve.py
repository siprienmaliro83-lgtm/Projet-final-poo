"""Modele SQLAlchemy de l'eleve."""

from __future__ import annotations

from models import db
from models.personne import Personne


class Eleve(db.Model, Personne):
    """Represente un eleve dans la base de donnees.

    Cette classe montre :
    - l'heritage via Personne,
    - la composition avec la relation vers plusieurs notes,
    - le polymorphisme en redefinissant afficher_infos().
    """

    __tablename__ = "eleve"

    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(120), nullable=False)
    notes = db.relationship(
        "Note",
        backref="eleve",
        lazy=True,
        cascade="all, delete-orphan",
    )

    def __init__(self, nom: str):
        Personne.__init__(self, nom)
        self.nom = nom

    def ajouter_note(self, note):
        """Ajoute une note a l'eleve en memoire.

        La relation SQLAlchemy s'occupe de la persistance.
        """

        self.notes.append(note)

    def calculer_moyenne(self) -> float:
        """Calcule la moyenne des notes de l'eleve."""

        if not self.notes:
            return 0.0
        total = sum(note.valeur for note in self.notes)
        return total / len(self.notes)

    def afficher_infos(self) -> str:
        """Redefinition polymorphique de la methode de la classe mere."""

        moyenne = self.calculer_moyenne()
        return f"Eleve: {self.nom} | Moyenne: {moyenne:.2f}"

