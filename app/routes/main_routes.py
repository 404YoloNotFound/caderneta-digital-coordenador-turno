from flask import Blueprint, jsonify

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    """Rota inicial para verificar que o servidor Flask esta operacional."""
    return jsonify({
        "status": "ok",
        "aplicacao": "Caderneta Digital do Coordenador de Turno",
        "mensagem": "Servidor Flask inicializado com sucesso."
    })
