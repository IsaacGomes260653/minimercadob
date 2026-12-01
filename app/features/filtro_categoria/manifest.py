from app.core.types.features import FeatureManifest, MenuItem, SlotContribution
from app.features.filtro_categoria.routes import bp, render_toolbar

manifest = FeatureManifest(
    id="filtro-categoria",
    name="Filtro por Categoria",
    blueprint=bp,
    menu=MenuItem(label="Categorias", endpoint="filtro_categoria.page", order=50),
    slots=[SlotContribution(slot="PRODUCT_LIST_TOOLBAR", renderer=render_toolbar)],
)
