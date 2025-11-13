#!/usr/bin/env python3
"""
Teste alternativo para gerar screenshots do Swagger UI usando wkhtmltopdf
"""
import subprocess
import os
import requests
import time
from datetime import datetime

def install_wkhtmltopdf():
    """Instalar wkhtmltopdf se não estiver disponível"""
    try:
        subprocess.run(["wkhtmltopdf", "--version"], capture_output=True, check=True)
        print("✅ wkhtmltopdf já está instalado")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("📦 Instalando wkhtmltopdf...")
        try:
            subprocess.run([
                "sudo", "apt-get", "update", "&&", 
                "sudo", "apt-get", "install", "-y", "wkhtmltopdf"
            ], shell=True, check=True)
            return True
        except subprocess.CalledProcessError:
            print("❌ Falha ao instalar wkhtmltopdf")
            return False

def generate_swagger_screenshots():
    """Gerar screenshots do Swagger UI"""
    
    # Criar diretório para screenshots
    screenshots_dir = "/home/ubuntu/environment/aidev/openfinance/screenshots"
    os.makedirs(screenshots_dir, exist_ok=True)
    
    base_url = "http://54.90.185.197:8001"
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # URLs para capturar
    urls_to_capture = [
        {
            "name": "swagger_docs",
            "url": f"{base_url}/docs",
            "description": "Documentação Swagger UI"
        },
        {
            "name": "openapi_json",
            "url": f"{base_url}/openapi.json",
            "description": "OpenAPI JSON Schema",
            "is_json": True
        }
    ]
    
    success_count = 0
    
    for item in urls_to_capture:
        try:
            print(f"📸 Capturando: {item['description']}")
            
            # Verificar se URL está acessível
            response = requests.get(item['url'], timeout=10)
            if response.status_code != 200:
                print(f"❌ URL não acessível: {response.status_code}")
                continue
            
            if item.get('is_json'):
                # Para JSON, salvar como arquivo de texto
                filename = f"{screenshots_dir}/{timestamp}_{item['name']}.json"
                with open(filename, 'w') as f:
                    f.write(response.text)
                print(f"✅ JSON salvo: {filename}")
            else:
                # Para HTML, tentar gerar screenshot
                filename = f"{screenshots_dir}/{timestamp}_{item['name']}.png"
                
                # Comando wkhtmltoimage (alternativa ao wkhtmltopdf)
                cmd = [
                    "wkhtmltoimage",
                    "--width", "1920",
                    "--height", "1080",
                    "--javascript-delay", "3000",
                    "--load-error-handling", "ignore",
                    item['url'],
                    filename
                ]
                
                try:
                    result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
                    if result.returncode == 0 and os.path.exists(filename):
                        file_size = os.path.getsize(filename)
                        print(f"✅ Screenshot salvo: {filename} ({file_size} bytes)")
                    else:
                        print(f"⚠️ Erro ao gerar screenshot: {result.stderr}")
                        # Fallback: salvar HTML
                        html_filename = f"{screenshots_dir}/{timestamp}_{item['name']}.html"
                        with open(html_filename, 'w') as f:
                            f.write(response.text)
                        print(f"📄 HTML salvo como fallback: {html_filename}")
                except subprocess.TimeoutExpired:
                    print(f"⏰ Timeout ao gerar screenshot")
                except FileNotFoundError:
                    print(f"❌ wkhtmltoimage não encontrado, salvando HTML")
                    html_filename = f"{screenshots_dir}/{timestamp}_{item['name']}.html"
                    with open(html_filename, 'w') as f:
                        f.write(response.text)
                    print(f"📄 HTML salvo: {html_filename}")
            
            success_count += 1
            
        except Exception as e:
            print(f"❌ Erro ao capturar {item['name']}: {e}")
    
    return success_count > 0

def test_swagger_functionality():
    """Testar funcionalidades básicas do Swagger"""
    
    base_url = "http://54.90.185.197:8001"
    
    tests = [
        {"name": "Status API", "url": f"{base_url}/status"},
        {"name": "Swagger Docs", "url": f"{base_url}/docs"},
        {"name": "OpenAPI JSON", "url": f"{base_url}/openapi.json"},
        {"name": "Currencies", "url": f"{base_url}/api/v1/exchange/currencies"},
        {"name": "Latest Rates", "url": f"{base_url}/api/v1/exchange/rates/latest"}
    ]
    
    print("\n🧪 Testando funcionalidades do Swagger:")
    print("-" * 50)
    
    success_count = 0
    
    for test in tests:
        try:
            response = requests.get(test['url'], timeout=10)
            if response.status_code == 200:
                print(f"✅ {test['name']}: OK ({response.status_code})")
                success_count += 1
            else:
                print(f"⚠️ {test['name']}: {response.status_code}")
        except Exception as e:
            print(f"❌ {test['name']}: Erro - {e}")
    
    return success_count, len(tests)

def verify_generated_files():
    """Verificar arquivos gerados"""
    screenshots_dir = "/home/ubuntu/environment/aidev/openfinance/screenshots"
    
    if not os.path.exists(screenshots_dir):
        print("❌ Diretório de screenshots não encontrado")
        return False
    
    files = os.listdir(screenshots_dir)
    
    if not files:
        print("❌ Nenhum arquivo gerado")
        return False
    
    print(f"\n📁 Arquivos gerados ({len(files)}):")
    for file in sorted(files):
        file_path = os.path.join(screenshots_dir, file)
        file_size = os.path.getsize(file_path)
        file_type = "🖼️" if file.endswith('.png') else "📄" if file.endswith('.html') else "📋"
        print(f"   {file_type} {file} ({file_size} bytes)")
    
    return len(files) > 0

if __name__ == "__main__":
    print("🚀 Iniciando teste de screenshots do Swagger UI")
    print("=" * 60)
    
    # Instalar dependências
    wkhtmltopdf_ok = install_wkhtmltopdf()
    
    # Testar funcionalidades
    func_success, func_total = test_swagger_functionality()
    
    # Gerar screenshots/arquivos
    screenshots_ok = generate_swagger_screenshots()
    
    # Verificar arquivos gerados
    files_ok = verify_generated_files()
    
    print("\n" + "=" * 60)
    print("📊 RESULTADO FINAL:")
    print(f"   Funcionalidades: {func_success}/{func_total} ({'✅ OK' if func_success >= 3 else '❌ FALHOU'})")
    print(f"   Screenshots/Arquivos: {'✅ GERADOS' if screenshots_ok else '❌ NÃO GERADOS'}")
    print(f"   Verificação: {'✅ OK' if files_ok else '❌ FALHOU'}")
    
    overall_success = func_success >= 3 and (screenshots_ok or files_ok)
    print(f"\n🎯 Status Geral: {'✅ SUCESSO' if overall_success else '❌ FALHOU'}")
    
    exit(0 if overall_success else 1)
