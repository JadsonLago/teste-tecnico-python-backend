"""Testes automatizados para a Log de Performance API usando pytest e TestClient do FastAPI."""

import pytest
from fastapi.testclient import TestClient

from app.main import app, registros_foco


@pytest.fixture(autouse=True)
def limpar_registros():
    """Limpa a lista global de registros antes de cada teste para garantir isolamento."""
    registros_foco.clear()


client = TestClient(app)


def test_valida_nivel_foco_invalido():
    """
    Teste de Validação:
    Tenta postar um nivel_foco igual a 6 e verifica se a API retorna erro 422 (Unprocessable Entity),
    conforme a regra de 1 a 5.
    """
    payload = {
        "nivel_foco": 6,
        "tempo_minutos": 30,
        "comentario": "Teste de validação",
        "categoria": "teste",
    }
    response = client.post("/registro-foco", json=payload)
    assert response.status_code == 422, (
        f"Esperado status 422 para nivel_foco=6, mas recebeu {response.status_code}"
    )


def test_diagnostico_calcula_media_corretamente():
    """
    Teste de Lógica:
    Insere três registros com focos variados e verifica se o diagnóstico calcula a média correta
    e retorna a mensagem de feedback esperada.
    """
    # Insere três registros: níveis 2, 4 e 5 → média = (2+4+5)/3 = 3.67
    registros = [
        {"nivel_foco": 2, "tempo_minutos": 20, "comentario": "Sessão 1", "categoria": "coding"},
        {"nivel_foco": 4, "tempo_minutos": 40, "comentario": "Sessão 2", "categoria": "estudo"},
        {"nivel_foco": 5, "tempo_minutos": 60, "comentario": "Sessão 3", "categoria": "coding"},
    ]
    for registro in registros:
        response = client.post("/registro-foco", json=registro)
        assert response.status_code == 201

    # Obtém o diagnóstico
    response = client.get("/diagnostico-produtividade")
    assert response.status_code == 200

    data = response.json()
    assert data["total_registros"] == 3
    assert data["media_foco"] == 3.67  # (2+4+5)/3 = 3.666... → round(3.666..., 2) = 3.67
    assert data["total_minutos"] == 120  # 20 + 40 + 60

    # Média 3.67 está entre 3 e 4 (inclusive), então deve retornar feedback de desempenho moderado
    assert "dentro do esperado" in data["diagnostico"], (
        f"Feedback inesperado para média 3.67: {data['diagnostico']}"
    )


def test_campo_categoria_mais_frequente():
    """
    Teste de Campo Extra:
    Verifica se o campo categoria_mais_frequente está sendo processado corretamente no resumo.
    """
    # Insere registros onde "coding" aparece 2x e "reunião" aparece 1x
    registros = [
        {"nivel_foco": 4, "tempo_minutos": 30, "comentario": "Codando", "categoria": "coding"},
        {"nivel_foco": 3, "tempo_minutos": 45, "comentario": "Reunião", "categoria": "reunião"},
        {"nivel_foco": 5, "tempo_minutos": 60, "comentario": "Mais código", "categoria": "coding"},
    ]
    for registro in registros:
        response = client.post("/registro-foco", json=registro)
        assert response.status_code == 201

    response = client.get("/diagnostico-produtividade")
    assert response.status_code == 200

    data = response.json()
    assert data["categoria_mais_frequente"] == "coding", (
        f"Esperado 'coding' como categoria mais frequente, mas recebeu '{data['categoria_mais_frequente']}'"
    )


def test_diagnostico_sem_registros_retorna_404():
    """
    Teste adicional: Verifica se a rota de diagnóstico retorna 404 quando não há registros.
    """
    response = client.get("/diagnostico-produtividade")
    assert response.status_code == 404
    assert "Nenhum registro de foco encontrado" in response.json()["detail"]
