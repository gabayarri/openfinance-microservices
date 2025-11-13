#!/usr/bin/env python3
"""
Teste Selenium para verificar funcionamento do Swagger UI com screenshots
"""
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os
from datetime import datetime

def test_swagger_with_screenshots():
    # Criar diretório para screenshots
    screenshots_dir = "/home/ubuntu/environment/aidev/openfinance/screenshots"
    os.makedirs(screenshots_dir, exist_ok=True)
    
    # Configurar Chrome
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.binary_location = "/snap/bin/chromium"
    
    # Usar chromedriver do sistema
    service = Service("/usr/bin/chromedriver")
    
    try:
        driver = webdriver.Chrome(service=service, options=chrome_options)
        print("✅ Chrome driver iniciado com sucesso")
        
        # URL do Swagger
        swagger_url = "http://54.90.185.197:8001/docs"
        print(f"🔍 Acessando: {swagger_url}")
        
        # Acessar página
        driver.get(swagger_url)
        time.sleep(3)  # Aguardar carregamento inicial
        
        # Screenshot 1: Página inicial
        screenshot_path = f"{screenshots_dir}/01_swagger_inicial.png"
        driver.save_screenshot(screenshot_path)
        print(f"📸 Screenshot salvo: {screenshot_path}")
        
        # Verificar título
        wait = WebDriverWait(driver, 10)
        wait.until(EC.title_contains("Exchange Service"))
        print(f"✅ Título verificado: {driver.title}")
        
        # Aguardar Swagger UI carregar
        swagger_ui = wait.until(EC.presence_of_element_located((By.ID, "swagger-ui")))
        print("✅ Swagger UI elemento encontrado")
        
        # Aguardar endpoints carregarem
        time.sleep(5)
        
        # Screenshot 2: Swagger carregado
        screenshot_path = f"{screenshots_dir}/02_swagger_carregado.png"
        driver.save_screenshot(screenshot_path)
        print(f"📸 Screenshot salvo: {screenshot_path}")
        
        # Verificar se há endpoints
        try:
            endpoints = driver.find_elements(By.CSS_SELECTOR, ".opblock")
            if endpoints:
                print(f"✅ Encontrados {len(endpoints)} endpoints")
                
                # Expandir primeiro endpoint
                first_endpoint = endpoints[0]
                driver.execute_script("arguments[0].scrollIntoView();", first_endpoint)
                first_endpoint.click()
                time.sleep(2)
                
                # Screenshot 3: Endpoint expandido
                screenshot_path = f"{screenshots_dir}/03_endpoint_expandido.png"
                driver.save_screenshot(screenshot_path)
                print(f"📸 Screenshot salvo: {screenshot_path}")
                
            else:
                print("⚠️ Nenhum endpoint visível")
        except Exception as e:
            print(f"⚠️ Erro ao verificar endpoints: {e}")
        
        # Verificar se há botão "Try it out"
        try:
            try_buttons = driver.find_elements(By.XPATH, "//button[contains(text(), 'Try it out')]")
            if try_buttons:
                print(f"✅ Encontrados {len(try_buttons)} botões 'Try it out'")
                
                # Clicar no primeiro "Try it out"
                try_buttons[0].click()
                time.sleep(2)
                
                # Screenshot 4: Try it out ativo
                screenshot_path = f"{screenshots_dir}/04_try_it_out.png"
                driver.save_screenshot(screenshot_path)
                print(f"📸 Screenshot salvo: {screenshot_path}")
                
            else:
                print("⚠️ Botões 'Try it out' não encontrados")
        except Exception as e:
            print(f"⚠️ Erro ao testar 'Try it out': {e}")
        
        # Screenshot final da página completa
        driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(1)
        screenshot_path = f"{screenshots_dir}/05_swagger_final.png"
        driver.save_screenshot(screenshot_path)
        print(f"📸 Screenshot final salvo: {screenshot_path}")
        
        print("✅ Teste Selenium concluído com sucesso")
        return True
        
    except Exception as e:
        print(f"❌ Erro durante teste Selenium: {e}")
        
        # Screenshot de erro se possível
        try:
            error_screenshot = f"{screenshots_dir}/error_{int(time.time())}.png"
            driver.save_screenshot(error_screenshot)
            print(f"📸 Screenshot de erro salvo: {error_screenshot}")
        except:
            pass
        
        return False
        
    finally:
        try:
            driver.quit()
            print("🔒 Chrome driver fechado")
        except:
            pass

def verify_screenshots():
    screenshots_dir = "/home/ubuntu/environment/aidev/openfinance/screenshots"
    
    if not os.path.exists(screenshots_dir):
        print("❌ Diretório de screenshots não encontrado")
        return False
    
    screenshots = [f for f in os.listdir(screenshots_dir) if f.endswith('.png')]
    
    if not screenshots:
        print("❌ Nenhum screenshot encontrado")
        return False
    
    print(f"\n📁 Screenshots gerados ({len(screenshots)}):")
    for screenshot in sorted(screenshots):
        file_path = os.path.join(screenshots_dir, screenshot)
        file_size = os.path.getsize(file_path)
        print(f"   📸 {screenshot} ({file_size} bytes)")
    
    return len(screenshots) > 0

if __name__ == "__main__":
    print("🚀 Iniciando teste Selenium do Swagger UI")
    print("=" * 60)
    
    success = test_swagger_with_screenshots()
    screenshots_ok = verify_screenshots()
    
    print("\n" + "=" * 60)
    print("📊 RESULTADO FINAL:")
    print(f"   Teste Selenium: {'✅ PASSOU' if success else '❌ FALHOU'}")
    print(f"   Screenshots: {'✅ GERADOS' if screenshots_ok else '❌ NÃO GERADOS'}")
    
    exit(0 if (success and screenshots_ok) else 1)
