"""Teste de integração do endpoint GET /filtro-categoria/api (Issue #1).

Cria um produto numa categoria só deste teste, para não depender do seed.
"""

from app.core import create_app
from app.core.database import session_scope
from app.core.models import Product

CATEGORIA_TESTE = "Categoria Teste Filtro Ação"


def _client():
    app = create_app()
    with session_scope() as db:
        db.add(
            Product(
                name="Produto Teste Filtro",
                description="produto usado no teste do filtro por categoria",
                category=CATEGORIA_TESTE,
                price=1.0,
                stock=1,
            )
        )
    return app.test_client()


def test_api_devolve_so_a_categoria_pedida_sem_diferenciar_acentos():
    response = _client().get(
        "/filtro-categoria/api", query_string={"categoria": "categoria teste filtro acao"}
    )

    assert response.status_code == 200
    dados = response.get_json()
    assert dados["total"] == len(dados["produtos"]) >= 1
    assert {produto["category"] for produto in dados["produtos"]} == {CATEGORIA_TESTE}


def test_api_categoria_inexistente_responde_200_com_lista_vazia():
    response = _client().get("/filtro-categoria/api", query_string={"categoria": "Inexistente"})

    assert response.status_code == 200
    assert response.get_json()["produtos"] == []
