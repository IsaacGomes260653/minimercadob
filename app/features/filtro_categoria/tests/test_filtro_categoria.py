from app.features.filtro_categoria.service import status


def test_status():
    assert status() == {"feature": "filtro-categoria", "status": "ok"}
