#!/usr/bin/env python3
"""
Teste Selenium para acessar Swagger UI via IP público
"""
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def test_swagger_public_access():
    # Configurar Chrome em modo headless
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.binary_location = "/snap/bin/chromium"
    
    driver = webdriver.Chrome(options=chrome_options)
    
    try:
        # URL do Swagger via IP público
        swagger_url = "http://54.90.185.197:8001/docs"
        print(f"Acessando: {swagger_url}")
        
        # Acessar a página
        driver.get(swagger_url)
        
        # Aguardar carregamento do Swagger UI
        wait = WebDriverWait(driver, 10)
        
        # Verificar se o título contém "Exchange Service"
        wait.until(EC.title_contains("Exchange Service"))
        print(f"✅ Título da página: {driver.title}")
        
        # Verificar se o Swagger UI carregou
        swagger_ui = wait.until(EC.presence_of_element_located((By.ID, "swagger-ui")))
        print("✅ Swagger UI carregado com sucesso")
        
        # Verificar se há endpoints visíveis
        time.sleep(2)  # Aguardar renderização completa
        
        # Procurar por elementos que indicam que a API foi carregada
        try:
            # Verificar se há seções de endpoints
            endpoints = driver.find_elements(By.CSS_SELECTOR, ".opblock")
            if endpoints:
                print(f"✅ Encontrados {len(endpoints)} endpoints na documentação")
            else:
                print("⚠️ Nenhum endpoint encontrado, mas Swagger UI carregou")
        except Exception as e:
            print(f"⚠️ Erro ao verificar endpoints: {e}")
        
        # Verificar se não há erros de conexão
        page_source = driver.page_source.lower()
        if "connection refused" in page_source or "cannot connect" in page_source:
            print("❌ Erro de conexão detectado na página")
            return False
        
        print("✅ Teste concluído com sucesso - Swagger acessível via IP público")
        return True
        
    except Exception as e:
        print(f"❌ Erro durante o teste: {e}")
        return False
        
    finally:
        driver.quit()

if __name__ == "__main__":
    success = test_swagger_public_access()
    exit(0 if success else 1)
