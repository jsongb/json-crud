#!/usr/bin/env python3
"""
Script de exemplo para testar a Cache API
"""

import requests
import base64
import json
import os

# Configuração
API_KEY = os.environ.get('API_KEY', 'default-secret-key')
BASE_URL = 'http://localhost:5000'

def create_auth_header():
    """Cria o header de autenticação Basic"""
    auth_string = f'user:{API_KEY}'
    encoded = base64.b64encode(auth_string.encode()).decode()
    return {'Authorization': f'Basic {encoded}'}

def test_health():
    """Testa o endpoint de health check"""
    print("🔍 Testando health check...")
    response = requests.get(f'{BASE_URL}/health')
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    print()

def test_save_data():
    """Testa o endpoint de salvar dados"""
    print("💾 Testando salvar dados...")
    
    data = {
        'key': 'teste-chave',
        'value': 'valor-de-teste'
    }
    
    headers = create_auth_header()
    headers['Content-Type'] = 'application/json'
    
    response = requests.post(f'{BASE_URL}/cache', json=data, headers=headers)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    print()

def test_get_data():
    """Testa o endpoint de consultar dados"""
    print("🔍 Testando consultar dados...")
    
    headers = create_auth_header()
    response = requests.get(f'{BASE_URL}/cache/teste-chave', headers=headers)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    print()

def test_list_keys():
    """Testa o endpoint de listar chaves"""
    print("📋 Testando listar chaves...")
    
    headers = create_auth_header()
    response = requests.get(f'{BASE_URL}/cache', headers=headers)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    print()

def test_save_multiple():
    """Testa salvando múltiplos dados"""
    print("📝 Testando salvar múltiplos dados...")
    
    test_data = [
        {'key': 'usuario1', 'value': 'João Silva'},
        {'key': 'usuario2', 'value': 'Maria Santos'},
        {'key': 'config', 'value': {'timeout': 30, 'debug': True}}
    ]
    
    headers = create_auth_header()
    headers['Content-Type'] = 'application/json'
    
    for data in test_data:
        response = requests.post(f'{BASE_URL}/cache', json=data, headers=headers)
        print(f"Salvando {data['key']}: {response.status_code}")
    
    print()

def test_get_all():
    """Testa consultando todos os dados salvos"""
    print("🔍 Testando consultar todos os dados...")
    
    headers = create_auth_header()
    
    keys = ['teste-chave', 'usuario1', 'usuario2', 'config']
    
    for key in keys:
        response = requests.get(f'{BASE_URL}/cache/{key}', headers=headers)
        print(f"Chave '{key}': {response.status_code}")
        if response.status_code == 200:
            print(f"  Valor: {response.json()['value']}")
    
    print()

def test_delete_data():
    """Testa o endpoint de deletar dados"""
    print("🗑️ Testando deletar dados...")
    
    headers = create_auth_header()
    response = requests.delete(f'{BASE_URL}/cache/teste-chave', headers=headers)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    print()

def test_invalid_auth():
    """Testa autenticação inválida"""
    print("🚫 Testando autenticação inválida...")
    
    # Header sem autenticação
    response = requests.get(f'{BASE_URL}/cache/teste-chave')
    print(f"Sem auth - Status: {response.status_code}")
    
    # Header com senha incorreta
    wrong_auth = base64.b64encode(b'user:senha-errada').decode()
    headers = {'Authorization': f'Basic {wrong_auth}'}
    response = requests.get(f'{BASE_URL}/cache/teste-chave', headers=headers)
    print(f"Senha incorreta - Status: {response.status_code}")
    print()

def main():
    """Executa todos os testes"""
    print("🚀 Iniciando testes da Cache API")
    print(f"API_KEY: {API_KEY}")
    print(f"Base URL: {BASE_URL}")
    print("=" * 50)
    
    try:
        test_health()
        test_save_data()
        test_get_data()
        test_list_keys()
        test_save_multiple()
        test_get_all()
        test_list_keys()
        test_delete_data()
        test_invalid_auth()
        
        print("✅ Todos os testes concluídos!")
        
    except requests.exceptions.ConnectionError:
        print("❌ Erro: Não foi possível conectar ao servidor.")
        print("Certifique-se de que a aplicação está rodando em http://localhost:5000")
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")

if __name__ == '__main__':
    main() 