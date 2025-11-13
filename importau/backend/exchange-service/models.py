"""
Modelos de dados para o microsserviço de Câmbio
Integração com SISBACEN/PTAX para dados de câmbio
"""
from sqlalchemy import Column, String, Float, Date, Time, DateTime, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from pydantic import BaseModel
from datetime import date, time, datetime
from typing import Optional
import os

# Configuração do banco de dados
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://exchange_user:exchange_pass@localhost:5432/exchange_db")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class ExchangeRate(Base):
    """
    Tabela de cotações de câmbio do SISBACEN/PTAX
    Armazena dados históricos e atuais de câmbio
    """
    __tablename__ = "exchange_rates"
    
    # Chave primária composta: data + moeda
    data_cotacao = Column(Date, primary_key=True, comment="Data da cotação")
    moeda = Column(String(3), primary_key=True, comment="Código da moeda (USD, EUR, etc)")
    
    # Taxas de câmbio
    taxa_compra = Column(Float, nullable=False, comment="Taxa de compra")
    taxa_venda = Column(Float, nullable=False, comment="Taxa de venda") 
    taxa_ptax = Column(Float, nullable=False, comment="Taxa PTAX oficial")
    
    # Metadados
    variacao_dia_percentual = Column(Float, comment="Variação percentual do dia")
    fonte = Column(String(50), default="SISBACEN", comment="Fonte dos dados")
    tipo_cambio = Column(String(20), default="COMERCIAL", comment="Tipo de câmbio")
    hora_atualizacao = Column(Time, comment="Hora da última atualização")

# Modelos Pydantic para API
class ExchangeRateBase(BaseModel):
    """Modelo base para cotação de câmbio"""
    data_cotacao: date
    moeda: str
    taxa_compra: float
    taxa_venda: float
    taxa_ptax: float
    variacao_dia_percentual: Optional[float] = None
    fonte: str = "SISBACEN"
    tipo_cambio: str = "COMERCIAL"
    hora_atualizacao: Optional[time] = None

class ExchangeRateCreate(ExchangeRateBase):
    """Modelo para criação de cotação"""
    pass

class ExchangeRateResponse(ExchangeRateBase):
    """Modelo de resposta da API"""
    
    class Config:
        from_attributes = True
        json_encoders = {
            float: lambda v: round(v, 4) if v is not None else None
        }

class ExchangeRateFilter(BaseModel):
    """Filtros para consulta de cotações"""
    moeda: Optional[str] = None
    data_inicio: Optional[date] = None
    data_fim: Optional[date] = None
    limit: Optional[int] = 100
    offset: Optional[int] = 0

def get_db():
    """Dependency para obter sessão do banco"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Criar tabelas
def create_tables():
    Base.metadata.create_all(bind=engine)
