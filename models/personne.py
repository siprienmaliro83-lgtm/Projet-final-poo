"""Classe de base pour illustrer l'heritage."""

from __future__ import annotations


class Personne:
    """Classe mere simple pour partager des comportements communs."""

    def __init__(self, nom: str):
        self.nom = nom

    def afficher_infos(self) -> str:
        """Retourne une description basique de la personne."""

        return f"Nom: {self.nom}"

