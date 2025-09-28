# Projeto 4: API do Ranking de Cursos de Comunicação

# FastAPI é o programa que cria a API; HTTPException serve para mandar erros.
from fastapi import FastAPI, HTTPException

# pandas é usado para ler e trabalhar com a tabela de dados (o arquivo .csv).
import pandas as pd

# uvicorn é o servidor que coloca a API no ar.
import uvicorn

# numpy ajuda o pandas a lidar com números e valores vazios.
import numpy as np

# Importa as bibliotecas para abrir o navegador automaticamente.
import webbrowser
from threading import Timer


# Cria uma lista vazia para guardar os dados dos cursos.
dados = []

# Tenta executar o código de carregar o arquivo.
try:
    # Usa o pandas para ler o arquivo .csv e transformar em uma tabela.
    df = pd.read_csv("dados/comunicacao.csv", delimiter=";", encoding="utf-8-sig")

    # Limpa os nomes das colunas, tirando espaços extras antes ou depois.
    df.columns = df.columns.str.strip()

    # Troca qualquer célula vazia (marcada como NaN) por um valor nulo (None).
    df = df.replace({np.nan: None})

    # Converte a tabela inteira para uma lista, que a API consegue entender.
    dados = df.to_dict(orient="records")

    # Mostra mensagens no terminal para avisar que tudo deu certo.
    print(">>> Dataset carregado e limpo com sucesso! <<<")
    print(f">>> Total de registros: {len(dados)} <<<")

# Se acontecer algum erro ao carregar o arquivo, este código é executado.
except Exception as e:
    print(f"ERRO ao carregar o arquivo de dados: {e}")


# Cria a aplicação da API, dando um título e descrição para a página de documentação.
app = FastAPI(
    title="API do Ranking de Cursos de Comunicação",
    version="1.0",
    description="Uma API para consultar o ranking de cursos de graduação em Comunicação.",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Função que será chamada para abrir o site no navegador.
def abrir_navegador():
    webbrowser.open("http://127.0.0.1:8000/docs")


# Define o que acontece quando alguém acessa a página principal do site (a raiz).
@app.get("/", tags=["Sistema"])
def home():
    """
    Retorna uma mensagem de boas-vindas e informações básicas sobre a API.
    """
    # Manda de volta uma resposta em formato JSON com informações do projeto.
    return {
        "projeto": "API do Ranking de Cursos de Comunicação",
        "versao": "1.0",
        "descricao": "API que serve dados de um ranking de cursos de Comunicação.",
        "total_registros": len(dados)
    }


# Define o que acontece quando alguém acessa a página /dados.
@app.get("/dados", tags=["Cursos"])
def listar_todos_os_cursos():
    """
    Endpoint BÁSICO: Retorna a lista completa com todos os cursos do dataset.
    """
    # Se a lista de dados estiver vazia (porque deu erro ao carregar),...
    if not dados:
        # ...manda uma mensagem de erro para o usuário.
        raise HTTPException(status_code=503, detail="A base de dados não está disponível.")
    
    # Se tudo estiver certo, manda a lista completa de cursos.
    return {"total": len(dados), "dados": dados}


# Define a página para buscar um item por um número que vem na URL (ex: /dados/5).
@app.get("/dados/{posicao_requisitada}", tags=["Cursos"])
def buscar_curso_por_posicao(posicao_requisitada: int):
    """
    Endpoint INTERMEDIÁRIO: Busca um curso pela sua posição no ranking.
    Exemplo de uso: /dados/5
    """
    # Procura em cada curso da lista.
    for curso in dados:
        # Pega o valor da coluna "Posição" de cada curso.
        posicao_no_dado = curso.get("Posição")
        
        # Se existir um valor de posição para este curso,...
        if posicao_no_dado is not None:
            # ...tenta transformar em número e compara com o que foi pedido.
            try:
                if int(posicao_no_dado) == posicao_requisitada:
                    # Se encontrar, devolve os dados daquele curso.
                    return {"curso": curso}
            # Se o valor não for um número, ignora e vai para o próximo.
            except (ValueError, TypeError):
                continue
    
    # Se terminar de procurar e não achar, manda um erro 404 (Não Encontrado).
    raise HTTPException(status_code=404, detail=f"Nenhum curso encontrado na posição {posicao_requisitada}.")


# Define a página de busca com filtros (ex: /buscar?estado=SP).
@app.get("/buscar", tags=["Cursos"])
def buscar_cursos(estado: str = None, tipo: str = None, limite: int = 10):
    """
    Endpoint INTERMEDIÁRIO: Busca cursos usando filtros opcionais.
    Exemplos: /buscar?estado=SP  ou  /buscar?tipo=Privada&limite=5
    """
    # Começa com a lista completa de cursos.
    resultados = dados
    
    # Se o usuário passou um 'estado' na URL,...
    if estado:
        # ...filtra a lista para manter apenas os cursos daquele estado.
        resultados = [d for d in dados if d.get("Estado") and str(d.get("Estado")).upper() == estado.upper()]
    
    # Se o usuário também passou um 'tipo',...
    if tipo:
        # ...filtra de novo a lista.
        resultados = [d for d in resultados if d.get("Pública ou Privada") and str(d.get("Pública ou Privada")).lower() == tipo.lower()]
    
    # Devolve os resultados encontrados, aplicando o limite de itens.
    return {
        "filtros_aplicados": {"estado": estado, "tipo": tipo, "limite": limite},
        "total_encontrado": len(resultados),
        "resultados": resultados[:limite]
    }


# Este código só roda quando você executa o arquivo diretamente com 'python main.py'.
if __name__ == "__main__":
    # Agenda a função para abrir o navegador 1 segundo depois que o servidor iniciar.
    Timer(1, abrir_navegador).start()

    # Inicia o servidor e coloca a API no ar para que possa ser acessada.
    # 'reload=True' faz o servidor reiniciar sozinho sempre que você salvar o código.
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)