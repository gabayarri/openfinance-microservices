"""
Microsserviço de Câmbio - Integração SISBACEN/PTAX
Fornece dados de cotações de moedas para o sistema IMPORTAÚ
"""
from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import and_, desc, func
from typing import List, Optional
from datetime import date, datetime
import csv
import os

from models import (
    ExchangeRate, ExchangeRateCreate, ExchangeRateResponse, 
    ExchangeRateFilter, get_db, create_tables
)

# Criar aplicação FastAPI
app = FastAPI(
    title="Exchange Service - IMPORTAÚ",
    description="Microsserviço de Câmbio com integração SISBACEN/PTAX",
    version="1.0.0",
    servers=[
        {"url": "http://54.90.185.197:8001", "description": "Production server"},
        {"url": "http://localhost:8001", "description": "Local development server"}
    ]
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Em produção, especificar domínios
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Criar tabelas na inicialização
@app.on_event("startup")
async def startup_event():
    create_tables()
    # Carregar dados iniciais do CSV se banco estiver vazio
    await load_initial_data()

async def load_initial_data():
    """Carrega dados iniciais do arquivo cambio.csv"""
    db = next(get_db())
    
    # Verificar se já existem dados
    existing_count = db.query(ExchangeRate).count()
    if existing_count > 0:
        return
    
    # Carregar dados do CSV
    csv_path = "/home/ubuntu/environment/aidev/openfinance/csv_exports/cambio.csv"
    if os.path.exists(csv_path):
        with open(csv_path, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                exchange_rate = ExchangeRate(
                    data_cotacao=datetime.strptime(row['data_cotacao'], '%Y-%m-%d').date(),
                    moeda=row['moeda'],
                    taxa_compra=float(row['taxa_compra']),
                    taxa_venda=float(row['taxa_venda']),
                    taxa_ptax=float(row['taxa_ptax']),
                    variacao_dia_percentual=float(row['variacao_dia_percentual']) if row['variacao_dia_percentual'] else None,
                    fonte=row['fonte'],
                    tipo_cambio=row['tipo_cambio'],
                    hora_atualizacao=datetime.strptime(row['hora_atualizacao'], '%H:%M:%S').time() if row['hora_atualizacao'] else None
                )
                db.add(exchange_rate)
            db.commit()
    db.close()

@app.get("/status")
async def health_check():
    """Endpoint de verificação de saúde do serviço"""
    return {"status": "healthy", "service": "exchange-service", "timestamp": datetime.now()}

@app.get("/api/v1/exchange/rates", response_model=List[ExchangeRateResponse])
async def get_exchange_rates(
    moeda: Optional[str] = Query(None, description="Código da moeda (USD, EUR, etc)"),
    data_inicio: Optional[date] = Query(None, description="Data inicial"),
    data_fim: Optional[date] = Query(None, description="Data final"),
    limit: int = Query(100, ge=1, le=1000, description="Limite de registros"),
    offset: int = Query(0, ge=0, description="Offset para paginação"),
    db: Session = Depends(get_db)
):
    """
    Obter cotações de câmbio com filtros
    Suporta filtros por moeda, período e paginação
    """
    query = db.query(ExchangeRate)
    
    # Aplicar filtros
    if moeda:
        query = query.filter(ExchangeRate.moeda == moeda.upper())
    if data_inicio:
        query = query.filter(ExchangeRate.data_cotacao >= data_inicio)
    if data_fim:
        query = query.filter(ExchangeRate.data_cotacao <= data_fim)
    
    # Ordenar por data decrescente
    query = query.order_by(desc(ExchangeRate.data_cotacao))
    
    # Aplicar paginação
    rates = query.offset(offset).limit(limit).all()
    
    # Debug: verificar se os dados estão corretos
    print(f"DEBUG: Encontrados {len(rates)} registros")
    if rates:
        first_rate = rates[0]
        print(f"DEBUG: Primeiro registro - Taxa compra: {first_rate.taxa_compra}, Taxa venda: {first_rate.taxa_venda}, Variação: {first_rate.variacao_dia_percentual}")
    
    return rates

@app.get("/api/v1/exchange/rates/latest", response_model=List[ExchangeRateResponse])
async def get_latest_rates(
    moeda: Optional[str] = Query(None, description="Código da moeda"),
    db: Session = Depends(get_db)
):
    """
    Obter cotações mais recentes por moeda
    Retorna a última cotação disponível para cada moeda
    """
    if moeda:
        # Buscar última cotação de uma moeda específica
        rate = db.query(ExchangeRate).filter(
            ExchangeRate.moeda == moeda.upper()
        ).order_by(desc(ExchangeRate.data_cotacao)).first()
        
        if not rate:
            raise HTTPException(status_code=404, detail=f"Cotação não encontrada para {moeda}")
        
        return [rate]
    else:
        # Buscar última cotação de todas as moedas
        subquery = db.query(
            ExchangeRate.moeda,
            func.max(ExchangeRate.data_cotacao).label('max_date')
        ).group_by(ExchangeRate.moeda).subquery()
        
        rates = db.query(ExchangeRate).join(
            subquery,
            and_(
                ExchangeRate.moeda == subquery.c.moeda,
                ExchangeRate.data_cotacao == subquery.c.max_date
            )
        ).all()
        
        return rates

@app.post("/api/v1/exchange/rates", response_model=ExchangeRateResponse)
async def create_exchange_rate(
    rate: ExchangeRateCreate,
    db: Session = Depends(get_db)
):
    """
    Criar nova cotação de câmbio
    Usado para inserir dados do SISBACEN/PTAX
    """
    # Verificar se já existe cotação para a data/moeda
    existing = db.query(ExchangeRate).filter(
        and_(
            ExchangeRate.data_cotacao == rate.data_cotacao,
            ExchangeRate.moeda == rate.moeda.upper()
        )
    ).first()
    
    if existing:
        raise HTTPException(
            status_code=400, 
            detail=f"Cotação já existe para {rate.moeda} em {rate.data_cotacao}"
        )
    
    # Criar nova cotação
    db_rate = ExchangeRate(**rate.dict())
    db_rate.moeda = db_rate.moeda.upper()
    
    db.add(db_rate)
    db.commit()
    db.refresh(db_rate)
    
    return db_rate

@app.get("/api/v1/exchange/currencies")
async def get_available_currencies(db: Session = Depends(get_db)):
    """
    Listar moedas disponíveis no sistema
    Retorna lista de códigos de moedas com dados
    """
    currencies = db.query(ExchangeRate.moeda).distinct().all()
    return {"currencies": [c[0] for c in currencies]}

@app.get("/api/v1/exchange/rates/{moeda}/{data_cotacao}", response_model=ExchangeRateResponse)
async def get_rate_by_currency_date(
    moeda: str,
    data_cotacao: date,
    db: Session = Depends(get_db)
):
    """
    Obter cotação específica por moeda e data
    Usado para consultas pontuais de cotação
    """
    rate = db.query(ExchangeRate).filter(
        and_(
            ExchangeRate.moeda == moeda.upper(),
            ExchangeRate.data_cotacao == data_cotacao
        )
    ).first()
    
    if not rate:
        raise HTTPException(
            status_code=404, 
            detail=f"Cotação não encontrada para {moeda} em {data_cotacao}"
        )
    
    return rate

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
