"""Point d'entree de l'application Flask."""

from __future__ import annotations

import os

from flask import Flask, render_template

from config import Config
from models import db, init_db
from routes.eleve_routes import eleve_bp
from routes.note_routes import note_bp
from services.classement_service import (
    calculer_statistiques_dashboard,
    obtenir_classement,
)


def create_app() -> Flask:
    """Fabrique et configure l'application Flask.

    L'utilisation d'une fonction factory rend l'application plus propre,
    plus testable et plus simple à maintenir.
    """

    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialisation de SQLAlchemy.
    db.init_app(app)

    # Enregistrement des blueprints pour séparer le code par domaine.
    app.register_blueprint(eleve_bp)
    app.register_blueprint(note_bp)

    @app.route("/")
    def index():
        """Page d'accueil affichant le tableau de bord."""
        stats = calculer_statistiques_dashboard()
        return render_template("index.html", stats=stats)

    @app.route("/classement")
    def classement_view():
        """Affiche le classement general des eleves."""
        classement = obtenir_classement()
        return render_template("classement.html", classement=classement)

    @app.context_processor
    def inject_globals():
        """Expose quelques informations globales aux templates."""
        return {
            "app_name": "Gestion des Notes d'Eleves",
        }

    @app.errorhandler(404)
    def page_not_found(_error):
        """Retourne une page d'erreur conviviale."""
        return render_template("404.html"), 404

    with app.app_context():
        # Creation automatique des tables si elles n'existent pas encore.
        init_db()

    return app


app = create_app()


if __name__ == "__main__":
    # Le port est configurable pour s'adapter facilement aux environnements.
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host="0.0.0.0", port=port)
