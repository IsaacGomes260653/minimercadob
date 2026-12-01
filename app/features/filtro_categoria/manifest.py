from app.core.types.features import FeatureManifest, MenuItem
from app.features.filtro_categoria.routes import bp

manifest = FeatureManifest(
    id="filtro-categoria",
    name="Filtro Categoria",
    blueprint=bp,
    menu=MenuItem(label="Filtro Categoria", endpoint="filtro_categoria.page", order=50),
    slots=[],
)
