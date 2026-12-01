from flask import Blueprint, jsonify, render_template

from app.features.filtro_categoria.service import status

bp = Blueprint("filtro_categoria", __name__, url_prefix="/filtro-categoria", template_folder="templates")


@bp.get("")
def page():
    return render_template("filtro-categoria.html")


@bp.get("/api")
def api():
    return jsonify(status())
