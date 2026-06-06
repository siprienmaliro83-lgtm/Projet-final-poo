"""Routes Flask pour la gestion des eleves."""

from __future__ import annotations

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from models import db
from models.eleve import Eleve
from models.note import Note
from services.classement_service import calculer_statistiques_dashboard


eleve_bp = Blueprint("eleves", __name__, url_prefix="/eleves")


@eleve_bp.route("/")
def lister_eleves():
    """Affiche la liste complete des eleves."""

    eleves = Eleve.query.all()
    stats = calculer_statistiques_dashboard()
    return render_template("eleves.html", eleves=eleves, stats=stats)


@eleve_bp.route("/ajouter", methods=["GET", "POST"])
def ajouter_eleve():
    """Ajoute un nouvel eleve."""

    if request.method == "POST":
        nom = request.form.get("nom", "").strip()
        if not nom:
            flash("Le nom de l'eleve est obligatoire.", "danger")
            return redirect(url_for("eleves.ajouter_eleve"))

        eleve = Eleve(nom=nom)
        db.session.add(eleve)
        db.session.commit()
        flash("Eleve ajoute avec succes.", "success")
        return redirect(url_for("eleves.lister_eleves"))

    return render_template("ajouter_eleve.html")


@eleve_bp.route("/modifier/<int:eleve_id>", methods=["GET", "POST"])
def modifier_eleve(eleve_id: int):
    """Modifie le nom d'un eleve."""

    eleve = db.session.get(Eleve, eleve_id)
    if eleve is None:
        abort(404)
    if request.method == "POST":
        nom = request.form.get("nom", "").strip()
        if not nom:
            flash("Le nom de l'eleve est obligatoire.", "danger")
            return redirect(url_for("eleves.modifier_eleve", eleve_id=eleve.id))

        eleve.nom = nom
        db.session.commit()
        flash("Eleve modifie avec succes.", "success")
        return redirect(url_for("eleves.lister_eleves"))

    return render_template("ajouter_eleve.html", eleve=eleve)


@eleve_bp.route("/supprimer/<int:eleve_id>", methods=["POST"])
def supprimer_eleve(eleve_id: int):
    """Supprime un eleve et ses notes associees."""

    eleve = db.session.get(Eleve, eleve_id)
    if eleve is None:
        abort(404)
    db.session.delete(eleve)
    db.session.commit()
    flash("Eleve supprime avec succes.", "success")
    return redirect(url_for("eleves.lister_eleves"))


@eleve_bp.route("/resultats/<int:eleve_id>")
def resultats_eleve(eleve_id: int):
    """Affiche les notes et la moyenne d'un eleve."""

    eleve = db.session.get(Eleve, eleve_id)
    if eleve is None:
        abort(404)
    return render_template("resultats.html", eleve=eleve, notes=eleve.notes)
