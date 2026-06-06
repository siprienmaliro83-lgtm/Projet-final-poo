"""Services lies aux statistiques et au classement des eleves."""

from __future__ import annotations

from models.eleve import Eleve
from models.note import Note


def calculer_statistiques_dashboard() -> dict:
    """Retourne les statistiques globales du tableau de bord."""

    total_eleves = Eleve.query.count()
    total_notes = Note.query.count()
    notes = Note.query.all()
    moyenne_generale = sum(note.valeur for note in notes) / len(notes) if notes else 0
    return {
        "total_eleves": total_eleves,
        "total_notes": total_notes,
        "moyenne_generale": moyenne_generale,
    }


def obtenir_classement() -> list[dict]:
    """Trie les eleves par moyenne decroissante."""

    eleves = Eleve.query.all()
    classement = []
    for eleve in eleves:
        classement.append(
            {
                "nom": eleve.nom,
                "moyenne": eleve.calculer_moyenne(),
            }
        )

    classement.sort(key=lambda item: item["moyenne"], reverse=True)

    for index, item in enumerate(classement, start=1):
        item["rang"] = index

    return classement

