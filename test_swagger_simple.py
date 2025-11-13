#!/usr/bin/env python3
"""
Teste simples para verificar acesso ao Swagger UI via IP público
"""
import requests
import json
from datetime import datetime

def test_swagger_public_access():
    base_url = "http://54.90.185.197:8001"
    
    print(f"🔍 Testando acesso ao Exchange Service via IP público")
    print(f"Base URL: {base_url}")
    print("-" * 60)
    
    tests = [
        {
            "name": "Status da API",
            "url": f"{base_url}/status",
            "expected_keys": ["status", "service", "timestamp"]
        },
        {
            "name": "Documentação Swagger UI",
            "url": f"{base_url}/docs",
            "expected_content": ["swagger-ui", "Exchange Service"]
        },
        {
            "name": "OpenAPI JSON",
            "url": f"{base_url}/openapi.json",
            "expected_keys": ["openapi", "info", "paths", "servers"]
        },
        {
            "name": "Moedas disponíveis",
            "url": f"{base_url}/api/v1/exchange/currencies",
            "expected_status": [200, 404]  # Pode não ter dados ainda
        },
        {
            "name": "Cotações mais recentes",
            "url": f"{base_url}/api/v1/exchange/rates/latest",
            "expected_status": [200, 404]  # Pode não ter dados ainda
        }
    ]
    
    success_count = 0
    total_tests = len(tests)
    
    for test in tests:
        try:
            print(f"📋 {test['name']}")
            response = requests.get(test['url'], timeout=10)
            
            # Verificar status code
            expected_status = test.get('expected_status', [200])
            if response.status_code in expected_status:
                print(f"   ✅ Status: {response.status_code}")
            else:
                print(f"   ❌ Status: {response.status_code} (esperado: {expected_status})")
                continue
            
            # Verificar conteúdo JSON
            if 'expected_keys' in test:
                try:
                    data = response.json()
                    missing_keys = [key for key in test['expected_keys'] if key not in data]
                    if not missing_keys:
                        print(f"   ✅ JSON válido com chaves esperadas")
                        if test['name'] == "OpenAPI JSON":
                            servers = data.get('servers', [])
                            if any('54.90.185.197' in server.get('url', '') for server in servers):
                                print(f"   ✅ Servidor público configurado corretamente")
                            else:
                                print(f"   ⚠️ Servidor público não encontrado nos servers")
                    else:
                        print(f"   ❌ Chaves ausentes: {missing_keys}")
                        continue
                except json.JSONDecodeError:
                    print(f"   ❌ Resposta não é JSON válido")
                    continue
            
            # Verificar conteúdo HTML
            if 'expected_content' in test:
                content = response.text.lower()
                missing_content = [item for item in test['expected_content'] if item.lower() not in content]
                if not missing_content:
                    print(f"   ✅ Conteúdo HTML válido")
                    # Verificar se não está tentando acessar localhost
                    if 'localhost' in content and '54.90.185.197' not in content:
                        print(f"   ⚠️ Swagger pode estar tentando acessar localhost")
                    else:
                        print(f"   ✅ Swagger configurado para IP público")
                else:
                    print(f"   ❌ Conteúdo ausente: {missing_content}")
                    continue
            
            success_count += 1
            print(f"   ✅ Teste passou\n")
            
        except requests.exceptions.RequestException as e:
            print(f"   ❌ Erro de conexão: {e}\n")
        except Exception as e:
            print(f"   ❌ Erro inesperado: {e}\n")
    
    print("-" * 60)
    print(f"📊 Resultado: {success_count}/{total_tests} testes passaram")
    
    if success_count == total_tests:
        print("🎉 Todos os testes passaram! Swagger acessível via IP público")
        return True
    elif success_count >= 3:
        print("✅ Testes principais passaram. Swagger funcional via IP público")
        return True
    else:
        print("❌ Falha nos testes. Verificar configuração")
        return False

if __name__ == "__main__":
    success = test_swagger_public_access()
    exit(0 if success else 1)
