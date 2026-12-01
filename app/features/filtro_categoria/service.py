"""Regras do filtro de produtos por categoria (Issue #1).

Funções puras: recebem qualquer objeto com o atributo ``category`` (os
``Product`` do banco ou objetos simples nos testes) e não acessam o banco.
"""

import unicodedata
from collections.abc import Iterable
from typing import Protocol, TypeVar


class TemCategoria(Protocol):
    category: str


P = TypeVar("P", bound=TemCategoria)


def status() -> dict[str, str]:
    return {"feature": "filtro-categoria", "status": "ok"}


def normalizar(texto: str | None) -> str:
    """Deixa o texto comparável: sem acentos, sem espaços nas pontas e em minúsculas."""
    decomposto = unicodedata.normalize("NFKD", texto or "")
    sem_acento = "".join(char for char in decomposto if not unicodedata.combining(char))
    return sem_acento.strip().casefold()


def listar_categorias(produtos: Iterable[TemCategoria]) -> list[str]:
    """Categorias distintas, em ordem alfabética, mantendo a grafia do cadastro."""
    por_chave: dict[str, str] = {}
    for produto in produtos:
        por_chave.setdefault(normalizar(produto.category), produto.category)
    return [por_chave[chave] for chave in sorted(por_chave)]


def filtrar_por_categoria(produtos: Iterable[P], categoria: str | None) -> list[P]:
    """Produtos da categoria pedida; sem categoria informada, devolve todos."""
    alvo = normalizar(categoria)
    if not alvo:
        return list(produtos)
    return [produto for produto in produtos if normalizar(produto.category) == alvo]
