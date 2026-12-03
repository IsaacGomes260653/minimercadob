from flask import Blueprint, jsonify, render_template, request

from app.core.database import session_scope
from app.core.services.market_service import list_products, product_to_dict
from app.features.filtro_categoria.service import (
    filtrar_por_categoria,
    listar_categorias,
    normalizar,
)

bp = Blueprint(
    "filtro_categoria",
    __name__,
    url_prefix="/filtro-categoria",
    template_folder="templates",
)


def render_toolbar(products=(), **_context) -> str:
    """Slot PRODUCT_LIST_TOOLBAR: seletor de categoria na barra do catálogo."""
    return render_template(
        "filtro-categoria-toolbar.html",
        categorias=listar_categorias(products),
        categoria_atual="",
    )


@bp.get("")
def page():
    categoria = request.args.get("categoria", "").strip()
    with session_scope() as db:
        produtos = list_products(db)
    categorias = listar_categorias(produtos)
    # Grafia do cadastro para a categoria pedida (ex.: "laticinios" -> "Laticínios").
    selecionada = next((c for c in categorias if normalizar(c) == normalizar(categoria)), "")
    return render_template(
        "filtro-categoria.html",
        produtos=filtrar_por_categoria(produtos, categoria),
        categorias=categorias,
        categoria_atual=selecionada,
        categoria_pedida=categoria,
    )


@bp.get("/api")
def api():
    categoria = request.args.get("categoria", "").strip()
    with session_scope() as db:
        produtos = filtrar_por_categoria(list_products(db), categoria)
        return jsonify(
            {
                "categoria": categoria or None,
                "total": len(produtos),
                "produtos": [product_to_dict(produto) for produto in produtos],
            }
        )
