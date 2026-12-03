"""Testes unitários das regras do filtro por categoria (Issue #1).

Usam objetos simples no lugar dos produtos do banco: testam só a regra.
"""

from types import SimpleNamespace

from app.features.filtro_categoria.service import (
    filtrar_por_categoria,
    listar_categorias,
    normalizar,
    status,
)


def _produto(nome: str, categoria: str) -> SimpleNamespace:
    return SimpleNamespace(name=nome, category=categoria)


CATALOGO = [
    _produto("Arroz", "Mercearia"),
    _produto("Café", "Bebidas"),
    _produto("Leite", "Laticínios"),
    _produto("Refrigerante", "Bebidas"),
    _produto("Sabonete", "Higiene"),
]


def _nomes(produtos) -> list[str]:
    return [produto.name for produto in produtos]


def test_status():
    assert status() == {"feature": "filtro-categoria", "status": "ok"}


def test_normalizar_ignora_acentos_maiusculas_e_espacos():
    assert normalizar("  Laticínios ") == "laticinios"
    assert normalizar("BEBIDAS") == "bebidas"
    assert normalizar(None) == ""


def test_filtrar_devolve_so_produtos_da_categoria():
    """Critério de aceite: Bebidas devolve apenas Café e Refrigerante."""
    assert _nomes(filtrar_por_categoria(CATALOGO, "Bebidas")) == ["Café", "Refrigerante"]


def test_filtrar_ignora_maiusculas_e_acentos():
    """Critério de aceite: "laticinios" (sem acento) encontra Laticínios."""
    assert _nomes(filtrar_por_categoria(CATALOGO, "laticinios")) == ["Leite"]
    assert _nomes(filtrar_por_categoria(CATALOGO, " BEBIDAS ")) == ["Café", "Refrigerante"]


def test_filtrar_categoria_inexistente_devolve_lista_vazia():
    """Critério de aceite: categoria inexistente devolve lista vazia, sem erro."""
    assert filtrar_por_categoria(CATALOGO, "Inexistente") == []


def test_filtrar_sem_categoria_devolve_todos():
    """Critério de aceite: sem categoria, todos os produtos voltam."""
    assert filtrar_por_categoria(CATALOGO, None) == CATALOGO
    assert filtrar_por_categoria(CATALOGO, "   ") == CATALOGO


def test_listar_categorias_distintas_em_ordem_alfabetica():
    assert listar_categorias(CATALOGO) == ["Bebidas", "Higiene", "Laticínios", "Mercearia"]


def test_listar_categorias_junta_grafias_equivalentes():
    produtos = [_produto("A", "Bebidas"), _produto("B", "bebidas"), _produto("C", "BEBÍDAS")]
    assert listar_categorias(produtos) == ["Bebidas"]


def test_listar_categorias_de_catalogo_vazio():
    assert listar_categorias([]) == []
