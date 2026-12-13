from app import create_app


def test_app_creation():
    """Verifica se a aplicacao Flask e criada correctamente."""
    app = create_app()
    assert app is not None


def test_index_route():
    """Verifica se a rota inicial responde com estado HTTP 200 e JSON esperado."""
    app = create_app()
    client = app.test_client()

    response = client.get("/")
    data = response.get_json()

    assert response.status_code == 200
    assert data["status"] == "ok"
