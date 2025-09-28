# Script de teste para a API de Cursos

# requests é usado para fazer as chamadas para as URLs da API.
import requests

# json ajuda a formatar a resposta para ficar mais fácil de ler.
import json

# Define o endereço onde a API está rodando.
BASE_URL = "http://127.0.0.1:8000"

# Cria uma função para mostrar o resultado de cada teste de forma organizada.
def imprimir_resposta(nome_teste, resposta):
    # Imprime um título para o teste.
    print(f"--- TESTE: {nome_teste} ---")
    
    # Se a resposta do servidor for 200 (sucesso), mostra o resultado.
    if resposta.status_code == 200:
        print("Status: SUCESSO")
        # Imprime o JSON formatado para facilitar a leitura.
        print(json.dumps(resposta.json(), indent=2, ensure_ascii=False))
    # Se a resposta for um erro, mostra o status e o detalhe.
    else:
        print(f"Status: FALHA (Código {resposta.status_code})")
        print(f"Detalhe: {resposta.text}")
    
    # Imprime uma linha para separar os testes.
    print("-" * 30 + "\n")


# Avisa no terminal que os testes vão começar.
print("Iniciando os testes da API de Cursos...\n")

# Tenta se conectar à API e rodar os testes.
try:
    # Teste 1: Chama o endpoint principal (/).
    resposta = requests.get(f"{BASE_URL}/")
    imprimir_resposta("Página Inicial", resposta)

    # Teste 2: Chama o endpoint para listar todos os cursos (/dados).
    resposta = requests.get(f"{BASE_URL}/dados")
    imprimir_resposta("Listar Todos os Cursos", resposta)

    # Teste 3: Chama o endpoint para buscar um curso que existe (/dados/3).
    resposta = requests.get(f"{BASE_URL}/dados/3")
    imprimir_resposta("Buscar Curso Posição 3", resposta)

    # Teste 4: Chama o endpoint para tentar buscar um curso que não existe (/dados/999).
    resposta = requests.get(f"{BASE_URL}/dados/999")
    imprimir_resposta("Buscar Curso Posição Inexistente", resposta)

    # Teste 5: Chama o endpoint para filtrar por estado (/buscar?estado=SP).
    resposta = requests.get(f"{BASE_URL}/buscar?estado=SP")
    imprimir_resposta("Filtrar por Estado (SP)", resposta)

# Se a API não estiver rodando, este código é executado.
except requests.exceptions.ConnectionError:
    print("ERRO: Não foi possível conectar à API.")
    print(f"Certifique-se de que sua API está rodando no endereço {BASE_URL}")


# Avisa no terminal que os testes terminaram.
print("Testes finalizados.")