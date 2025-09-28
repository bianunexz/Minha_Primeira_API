# Projeto 4: API Ranking de Cursos
Descrição
API criada com FastAPI que disponibiliza dados sobre o ranking de cursos de Comunicação. Os dados são lidos de um arquivo CSV.

## Tecnologias

-Python

-FastAPI

-Uvicorn

-Pandas

## Como Executar
Este projeto contém duas versões do arquivo principal.

## Opção 1: Rodar a API Padrão (main.py)
Esta versão apenas inicia o servidor. Você precisa abrir o navegador manualmente.

### Instale as dependências:

pip install -r requirements.txt

### Execute o servidor:

python main.py

Acesse a documentação para testar:
Abra o navegador em http://127.0.0.1:8000/docs

## Opção 2: Rodar a API que Abre o Site Sozinha (main1.py)
Esta versão inicia o servidor e abre a página de documentação no seu navegador automaticamente.

### Execute o servidor:

python main1.py

## Endpoints Disponíveis
GET /: Informações básicas sobre a API.

GET /dados: Retorna a lista completa de todos os cursos.

GET /dados/{posicao}: Busca um curso pela sua posição no ranking.

GET /buscar: Filtra os cursos por estado e/ou tipo (Pública/Privada).