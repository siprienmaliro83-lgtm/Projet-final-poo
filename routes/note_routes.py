"""Routes Flask pour la gestion des notes."""

from __future__ import annotations

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from models import db
from models.eleve import Eleve
from models.exceptions import NoteInvalideException
from models.note import Note


note_bp = Blueprint("notes", __name__, url_prefix="/notes")


@note_bp.route("/ajouter", methods=["GET", "POST"])
def ajouter_note():
    """Ajoute une note a un eleve."""

    eleves = Eleve.query.all()
    if request.method == "POST":
        try:
            eleve_id = int(request.form.get("eleve_id", "0"))
            matiere = request.form.get("matiere", "").strip()
            valeur = float(request.form.get("valeur", "0"))

            if not matiere:
                flash("La matiere est obligatoire.", "danger")
                return redirect(url_for("notes.ajouter_note"))

            if db.session.get(Eleve, eleve_id) is None:
                flash("Veuillez choisir un eleve valide.", "danger")
                return redirect(url_for("notes.ajouter_note"))

            note = Note(matiere=matiere, valeur=valeur, eleve_id=eleve_id)
            db.session.add(note)
            db.session.commit()
            flash("Note ajoutee avec succes.", "success")
            return redirect(url_for("eleves.lister_eleves"))

        except ValueError:
            flash("La valeur de la note doit etre numerique.", "danger")
        except NoteInvalideException as exc:
            flash(str(exc), "danger")

    return render_template("ajouter_note.html", eleves=eleves)


@note_bp.route("/modifier/<int:note_id>", methods=["GET", "POST"])
def modifier_note(note_id: int):
    """Modifie une note existante."""

    note = db.session.get(Note, note_id)
    if note is None:
        abort(404)
    eleves = Eleve.query.all()

    if request.method == "POST":
        try:
            nouvel_eleve_id = int(request.form.get("eleve_id", note.eleve_id))
            matiere = request.form.get("matiere", "").strip()
            valeur = Note.valider_note(
                float(request.form.get("valeur", note.valeur))
            )

            if not matiere:
                flash("La matiere est obligatoire.", "danger")
                return redirect(url_for("notes.modifier_note", note_id=note.id))

            if db.session.get(Eleve, nouvel_eleve_id) is None:
                flash("Veuillez choisir un eleve valide.", "danger")
                return redirect(url_for("notes.modifier_note", note_id=note.id))

            note.eleve_id = nouvel_eleve_id
            note.matiere = matiere
            note.valeur = valeur
            db.session.commit()
            flash("Note modifiee avec succes.", "success")
            return redirect(url_for("eleves.resultats_eleve", eleve_id=note.eleve_id))
        except ValueError:
            flash("La valeur de la note doit etre numerique.", "danger")
        except NoteInvalideException as exc:
            flash(str(exc), "danger")

    return render_template("ajouter_note.html", note=note, eleves=eleves)


@note_bp.route("/supprimer/<int:note_id>", methods=["POST"])
def supprimer_note(note_id: int):
    """Supprime une note."""

    note = db.session.get(Note, note_id)
    if note is None:
        abort(404)
    eleve_id = note.eleve_id
    db.session.delete(note)
    db.session.commit()
    flash("Note supprimee avec succes.", "success")
    return redirect(url_for("eleves.resultats_eleve", eleve_id=eleve_id))
