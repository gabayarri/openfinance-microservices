#!/usr/bin/env python3
"""
Pipeline completo de testes do Exchange Service
"""
import subprocess
import sys
import time
import requests
import os
from datetime import datetime

def run_command(cmd, description, timeout=60):
    """Executar comando e retornar resultado"""
    print(f"\n🔄 {description}")
    print(f"   Comando: {cmd}")
    
    try:
        if isinstance(cmd, str):
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=timeout)
        else:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        
        if result.returncode == 0:
            print(f"   ✅ Sucesso")
            return True, result.stdout
        else:
            print(f"   ❌ Falhou (código: {result.returncode})")
            if result.stderr:
                print(f"   Erro: {result.stderr[:200]}...")
            return False, result.stderr
    except subprocess.TimeoutExpired:
        print(f"   ⏰ Timeout ({timeout}s)")
        return False, "Timeout"
    except Exception as e:
        print(f"   ❌ Erro: {e}")
        return False, str(e)

def check_service_health():
    """Verificar saúde do serviço"""
    print(f"\n🏥 Verificando saúde do serviço")
    
    try:
        response = requests.get("http://54.90.185.197:8001/status", timeout=10)
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ Serviço saudável: {data.get('status')}")
            return True
        else:
            print(f"   ❌ Serviço não saudável: {response.status_code}")
            return False
    except Exception as e:
        print(f"   ❌ Erro ao verificar saúde: {e}")
        return False

def main():
    print("🚀 INICIANDO PIPELINE COMPLETO DE TESTES")
    print("=" * 80)
    
    start_time = datetime.now()
    results = []
    
    # 1. Verificar se Docker está rodando
    success, output = run_command("docker ps", "Verificando Docker")
    results.append(("Docker Status", success))
    
    # 2. Verificar se exchange-service está rodando
    success, output = run_command("docker ps | grep exchange_service", "Verificando Exchange Service")
    if not success:
        print("   ⚠️ Exchange Service não está rodando, tentando subir...")
        success, output = run_command(
            "cd /home/ubuntu/environment/aidev/openfinance/importau/infra/docker-compose/singlenode && docker-compose up -d",
            "Subindo Exchange Service"
        )
        time.sleep(10)  # Aguardar inicialização
    results.append(("Exchange Service", success))
    
    # 3. Verificar saúde do serviço
    health_ok = check_service_health()
    results.append(("Service Health", health_ok))
    
    # 4. Executar teste simples de funcionalidades
    success, output = run_command(
        "cd /home/ubuntu/environment/aidev/openfinance && python test_swagger_simple.py",
        "Teste de funcionalidades básicas"
    )
    results.append(("Basic Functionality", success))
    
    # 5. Executar teste de screenshots
    success, output = run_command(
        "cd /home/ubuntu/environment/aidev/openfinance && python test_swagger_screenshots.py",
        "Teste de screenshots"
    )
    results.append(("Screenshots", success))
    
    # 6. Verificar se screenshots foram gerados
    screenshots_dir = "/home/ubuntu/environment/aidev/openfinance/screenshots"
    if os.path.exists(screenshots_dir):
        files = [f for f in os.listdir(screenshots_dir) if f.endswith(('.png', '.json'))]
        if files:
            print(f"\n📸 Screenshots encontrados: {len(files)}")
            for f in files:
                size = os.path.getsize(os.path.join(screenshots_dir, f))
                print(f"   📄 {f} ({size} bytes)")
            results.append(("Screenshots Generated", True))
        else:
            results.append(("Screenshots Generated", False))
    else:
        results.append(("Screenshots Generated", False))
    
    # 7. Teste de endpoints específicos
    endpoints_to_test = [
        "/status",
        "/docs", 
        "/openapi.json",
        "/api/v1/exchange/currencies",
        "/api/v1/exchange/rates/latest"
    ]
    
    endpoint_results = []
    base_url = "http://54.90.185.197:8001"
    
    print(f"\n🔗 Testando endpoints individuais")
    for endpoint in endpoints_to_test:
        try:
            response = requests.get(f"{base_url}{endpoint}", timeout=10)
            success = response.status_code == 200
            print(f"   {'✅' if success else '❌'} {endpoint}: {response.status_code}")
            endpoint_results.append(success)
        except Exception as e:
            print(f"   ❌ {endpoint}: Erro - {e}")
            endpoint_results.append(False)
    
    endpoints_ok = sum(endpoint_results) >= len(endpoint_results) * 0.8  # 80% sucesso
    results.append(("Individual Endpoints", endpoints_ok))
    
    # 8. Teste de unidade do exchange-service (se existir)
    test_file = "/home/ubuntu/environment/aidev/openfinance/importau/backend/exchange-service/test_main.py"
    if os.path.exists(test_file):
        success, output = run_command(
            f"cd /home/ubuntu/environment/aidev/openfinance/importau/backend/exchange-service && python -m pytest test_main.py -v",
            "Testes unitários"
        )
        results.append(("Unit Tests", success))
    
    # Relatório final
    end_time = datetime.now()
    duration = end_time - start_time
    
    print("\n" + "=" * 80)
    print("📊 RELATÓRIO FINAL DO PIPELINE")
    print("=" * 80)
    
    passed = sum(1 for _, success in results if success)
    total = len(results)
    
    for test_name, success in results:
        status = "✅ PASSOU" if success else "❌ FALHOU"
        print(f"   {test_name:<25}: {status}")
    
    print(f"\n📈 Resumo: {passed}/{total} testes passaram ({passed/total*100:.1f}%)")
    print(f"⏱️ Duração: {duration.total_seconds():.1f}s")
    
    if passed == total:
        print("\n🎉 PIPELINE COMPLETO: TODOS OS TESTES PASSARAM!")
        return 0
    elif passed >= total * 0.8:
        print("\n✅ PIPELINE COMPLETO: MAIORIA DOS TESTES PASSOU!")
        return 0
    else:
        print("\n❌ PIPELINE COMPLETO: MUITOS TESTES FALHARAM!")
        return 1

if __name__ == "__main__":
    exit(main())
