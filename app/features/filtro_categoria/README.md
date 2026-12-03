# Filtro por Categoria

Issue #1. Permite ver apenas os produtos de uma categoria do catálogo.

- **Catálogo:** seletor de categoria na barra do catálogo (slot `PRODUCT_LIST_TOOLBAR`).
- **Página:** `GET /filtro-categoria?categoria=Bebidas`
- **API:** `GET /filtro-categoria/api?categoria=Bebidas`, que responde com `categoria`, `total` e `produtos`.

A comparação ignora maiúsculas, minúsculas e acentos: `laticinios` encontra `Laticínios`.
Sem categoria, a página e a API devolvem todos os produtos. Uma categoria inexistente devolve uma lista vazia.

Regras em `service.py` (`normalizar`, `listar_categorias`, `filtrar_por_categoria`).
