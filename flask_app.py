import os
import json
import base64
from functools import wraps
from flask import Flask, request, jsonify

app = Flask(__name__)

# Configuração do token fixo para autenticação Basic
ENV = 'development'
CACHE_FILE = 'cache_data.json'
# O token fixo será "Basic 123" (ou seja, Authorization: Basic 123)
BASIC_TOKEN = "123"

def load_cache():
    """Carrega dados do cache do arquivo"""
    if os.path.exists(CACHE_FILE):
        try:
            with open(CACHE_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return {}
    return {}

def save_cache(data):
    """Salva dados no cache para o arquivo"""
    with open(CACHE_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def require_auth(f):
    """Decorator para verificar autenticação Basic simplificada"""
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get('Authorization')
        if not auth_header:
            return jsonify({'error': 'Authorization header required'}), 401

        # Espera exatamente "Basic 123"
        if auth_header.strip() != "Basic 123":
            return jsonify({'error': 'Invalid credentials'}), 401

        return f(*args, **kwargs)
    return decorated

@app.route('/health')
def health_check():
    """Endpoint para verificar se a aplicação está funcionando"""
    return jsonify({'status': 'ok', 'message': 'Cache API is running'})

@app.route('/cache', methods=['POST'])
@require_auth
def save_data():
    """Endpoint para salvar dados no cache"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'JSON data required'}), 400
        
        if 'key' not in data:
            return jsonify({'error': 'Key is required'}), 400
        
        if 'value' not in data:
            return jsonify({'error': 'Value is required'}), 400
        
        key = data['key']
        value = data['value']
        
        # Carrega cache atual
        cache_data = load_cache()
        
        # Salva novo dado
        cache_data[key] = value
        
        # Persiste no arquivo
        save_cache(cache_data)
        
        return jsonify({
            'message': 'Data saved successfully',
            'key': key,
            'value': value
        }), 201
        
    except Exception as e:
        return jsonify({'error': f'Internal server error: {str(e)}'}), 500

@app.route('/cache/<key>', methods=['GET'])
@require_auth
def get_data(key):
    """Endpoint para consultar dados do cache"""
    try:
        # Carrega cache atual
        cache_data = load_cache()
        
        if key not in cache_data:
            return jsonify({'error': 'Key not found'}), 404
        
        return jsonify({
            'key': key,
            'value': cache_data[key]
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Internal server error: {str(e)}'}), 500

@app.route('/cache', methods=['GET'])
@require_auth
def list_keys():
    """Endpoint para listar todas as chaves do cache"""
    try:
        cache_data = load_cache()
        
        return jsonify({
            'keys': list(cache_data.keys()),
            'total_keys': len(cache_data)
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Internal server error: {str(e)}'}), 500

@app.route('/cache/<key>', methods=['DELETE'])
@require_auth
def delete_data(key):
    """Endpoint para deletar dados do cache"""
    try:
        cache_data = load_cache()
        
        if key not in cache_data:
            return jsonify({'error': 'Key not found'}), 404
        
        # Remove a chave
        deleted_value = cache_data.pop(key)
        
        # Persiste as mudanças
        save_cache(cache_data)
        
        return jsonify({
            'message': 'Data deleted successfully',
            'key': key,
            'deleted_value': deleted_value
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Internal server error: {str(e)}'}), 500

if __name__ == '__main__' and ENV == 'development':
    # Cria o arquivo de cache se não existir
    if not os.path.exists(CACHE_FILE):
        save_cache({})
    
    print(f"Cache API iniciada com token fixo: Basic 123")
    print("Endpoints disponíveis:")
    print("- POST /cache - Salvar dados")
    print("- GET /cache/<key> - Consultar dados")
    print("- GET /cache - Listar todas as chaves")
    print("- DELETE /cache/<key> - Deletar dados")
    print("- GET /health - Verificar status")
    
    app.run(debug=True, host='0.0.0.0', port=5000)