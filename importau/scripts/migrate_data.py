#!/usr/bin/env python3
"""
Script de migração de dados para o Exchange Service
Carrega dados do arquivo cambio.csv no banco de dados
"""
import csv
import psycopg2
from datetime import datetime
import os

def migrate_exchange_data():
    """Migra dados de câmbio do CSV para o banco"""
    
    # Configuração do banco
    conn_params = {
        'host': 'localhost',
        'port': '5432',
        'database': 'exchange_db',
        'user': 'exchange_user',
        'password': 'exchange_pass'
    }
    
    try:
        # Conectar ao banco
        conn = psycopg2.connect(**conn_params)
        cursor = conn.cursor()
        
        # Criar tabela se não existir
        create_table_sql = """
        CREATE TABLE IF NOT EXISTS exchange_rates (
            data_cotacao DATE NOT NULL,
            moeda VARCHAR(3) NOT NULL,
            taxa_compra FLOAT NOT NULL,
            taxa_venda FLOAT NOT NULL,
            taxa_ptax FLOAT NOT NULL,
            variacao_dia_percentual FLOAT,
            fonte VARCHAR(50) DEFAULT 'SISBACEN',
            tipo_cambio VARCHAR(20) DEFAULT 'COMERCIAL',
            hora_atualizacao TIME,
            PRIMARY KEY (data_cotacao, moeda)
        );
        """
        cursor.execute(create_table_sql)
        
        # Verificar se já existem dados
        cursor.execute("SELECT COUNT(*) FROM exchange_rates")
        count = cursor.fetchone()[0]
        
        if count > 0:
            print(f"✅ Dados já existem no banco ({count} registros)")
            return
        
        # Carregar dados do CSV
        csv_path = "/home/ubuntu/environment/aidev/openfinance/csv_exports/cambio.csv"
        
        if not os.path.exists(csv_path):
            print(f"❌ Arquivo CSV não encontrado: {csv_path}")
            return
        
        print(f"📂 Carregando dados de: {csv_path}")
        
        with open(csv_path, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            records_inserted = 0
            
            for row in reader:
                insert_sql = """
                INSERT INTO exchange_rates 
                (data_cotacao, moeda, taxa_compra, taxa_venda, taxa_ptax, 
                 variacao_dia_percentual, fonte, tipo_cambio, hora_atualizacao)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (data_cotacao, moeda) DO NOTHING
                """
                
                # Preparar dados
                hora_atualizacao = None
                if row['hora_atualizacao']:
                    hora_atualizacao = datetime.strptime(row['hora_atualizacao'], '%H:%M:%S').time()
                
                variacao = None
                if row['variacao_dia_percentual']:
                    variacao = float(row['variacao_dia_percentual'])
                
                values = (
                    datetime.strptime(row['data_cotacao'], '%Y-%m-%d').date(),
                    row['moeda'],
                    float(row['taxa_compra']),
                    float(row['taxa_venda']),
                    float(row['taxa_ptax']),
                    variacao,
                    row['fonte'],
                    row['tipo_cambio'],
                    hora_atualizacao
                )
                
                cursor.execute(insert_sql, values)
                records_inserted += 1
        
        # Confirmar transação
        conn.commit()
        print(f"✅ Migração concluída: {records_inserted} registros inseridos")
        
        # Mostrar estatísticas
        cursor.execute("SELECT COUNT(*) FROM exchange_rates")
        total_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(DISTINCT moeda) FROM exchange_rates")
        currency_count = cursor.fetchone()[0]
        
        print(f"📊 Total de registros: {total_count}")
        print(f"💱 Moedas disponíveis: {currency_count}")
        
    except Exception as e:
        print(f"❌ Erro na migração: {e}")
        if conn:
            conn.rollback()
    
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

if __name__ == "__main__":
    migrate_exchange_data()
