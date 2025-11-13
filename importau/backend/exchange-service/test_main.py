"""
Testes unitários para o Exchange Service
Valida funcionalidades do microsserviço de câmbio
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from datetime import date, time

from main import app
from models import Base, get_db, ExchangeRate

# Configurar banco de teste em memória
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

@pytest.fixture(scope="module")
def client():
    # Criar tabelas de teste
    Base.metadata.create_all(bind=engine)
    with TestClient(app) as c:
        yield c
    # Limpar após testes
    Base.metadata.drop_all(bind=engine)

def test_health_check(client):
    """Testa endpoint de saúde do serviço"""
    response = client.get("/status")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["service"] == "exchange-service"

def test_create_exchange_rate(client):
    """Testa criação de nova cotação"""
    rate_data = {
        "data_cotacao": "2024-11-06",
        "moeda": "USD",
        "taxa_compra": 5.25,
        "taxa_venda": 5.30,
        "taxa_ptax": 5.275,
        "variacao_dia_percentual": 0.15,
        "fonte": "SISBACEN",
        "tipo_cambio": "COMERCIAL"
    }
    
    response = client.post("/api/v1/exchange/rates", json=rate_data)
    assert response.status_code == 200
    data = response.json()
    assert data["moeda"] == "USD"
    assert data["taxa_ptax"] == 5.275

def test_get_exchange_rates(client):
    """Testa listagem de cotações"""
    response = client.get("/api/v1/exchange/rates")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

def test_get_latest_rates(client):
    """Testa obtenção de cotações mais recentes"""
    response = client.get("/api/v1/exchange/rates/latest")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

def test_get_available_currencies(client):
    """Testa listagem de moedas disponíveis"""
    response = client.get("/api/v1/exchange/currencies")
    assert response.status_code == 200
    data = response.json()
    assert "currencies" in data
    assert isinstance(data["currencies"], list)

def test_get_rate_by_currency_date(client):
    """Testa busca de cotação por moeda e data"""
    # Primeiro criar uma cotação
    rate_data = {
        "data_cotacao": "2024-11-07",
        "moeda": "EUR",
        "taxa_compra": 5.60,
        "taxa_venda": 5.65,
        "taxa_ptax": 5.625,
        "variacao_dia_percentual": 0.20
    }
    client.post("/api/v1/exchange/rates", json=rate_data)
    
    # Buscar a cotação criada
    response = client.get("/api/v1/exchange/rates/EUR/2024-11-07")
    assert response.status_code == 200
    data = response.json()
    assert data["moeda"] == "EUR"
    assert data["taxa_ptax"] == 5.625

def test_duplicate_rate_error(client):
    """Testa erro ao criar cotação duplicada"""
    rate_data = {
        "data_cotacao": "2024-11-08",
        "moeda": "GBP",
        "taxa_compra": 6.80,
        "taxa_venda": 6.85,
        "taxa_ptax": 6.825
    }
    
    # Primeira criação deve funcionar
    response1 = client.post("/api/v1/exchange/rates", json=rate_data)
    assert response1.status_code == 200
    
    # Segunda criação deve falhar
    response2 = client.post("/api/v1/exchange/rates", json=rate_data)
    assert response2.status_code == 400

def test_filter_by_currency(client):
    """Testa filtro por moeda"""
    response = client.get("/api/v1/exchange/rates?moeda=USD")
    assert response.status_code == 200
    data = response.json()
    for rate in data:
        assert rate["moeda"] == "USD"

def test_pagination(client):
    """Testa paginação de resultados"""
    response = client.get("/api/v1/exchange/rates?limit=5&offset=0")
    assert response.status_code == 200
    data = response.json()
    assert len(data) <= 5
