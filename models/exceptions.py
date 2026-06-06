"""Exceptions personnalisees du projet."""


class NoteInvalideException(Exception):
    """Leve lorsqu'une note n'est pas dans l'intervalle [0, 20]."""

    pass

