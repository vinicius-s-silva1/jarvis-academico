# JARVIS Acadêmico

Projeto desenvolvido para a disciplina utilizando RAG, Tool Calling e a LLM Gemma 12B para auxiliar estudantes em atividades acadêmicas.


## Objetivo

O projeto tem como objetivo auxiliar estudantes em atividades acadêmicas utilizando Inteligência Artificial, permitindo:

-consulta de materiais acadêmicos
-gerenciamento de agenda
-gerenciamento de tarefas
-respostas baseadas em documentos
-integração entre múltiplas ferramentas

---

# Tecnologias Utilizadas

-Python
-LangChain
-ChromaDB
-Sentence Transformers
-Gradio
-OpenAI Client
-Gemma 12B
-JSON

---

# Estrutura do Projeto

jarvis-academico
│
├── app.py
├── rag.py
├── agenda.py
├── tarefas.py
├── tools.py
├── logs.py
│
├── banco/
│   ├── agenda.json
│   ├── tarefas.json
│   ├── logs.json
│
├── data/
│   ├── PDFs acadêmicos
│
└── README.md

# Funcionalidades
3.1 Consulta a materiais (RAG)

O sistema é capaz de:
-carregar documentos PDF
-dividir documentos em chunks
-gerar embeddings
-realizar busca vetorial
-responder perguntas com base nos materiais

Exemplos:
"Explique inteligência artificial"
"O que é machine learning?"
"Resuma mineração de dados"

3.2 Agenda Acadêmica

O sistema permite:
-listar agenda
-consultar compromissos
-armazenar eventos localmente

Exemplos:
"O que tenho hoje?"
"Liste minha agenda"

3.3 Lista de Tarefas

O sistema permite:
-adicionar tarefas
-listar tarefas
-concluir tarefas

Exemplos:
"Adicionar tarefa estudar IA"
"Liste minhas tarefas"
"Concluir tarefa 0"

# Tool Calling
O sistema implementa Tool Calling utilizando a Gemma 12B.

Ferramentas implementadas:
-consultar_agenda
-listar_tarefas
-adicionar_tarefa
-concluir_tarefa
-buscar_material_rag

A Gemma 12B identifica a intenção do usuário e escolhe qual ferramenta utilizar.

# Logs

O sistema registra logs contendo:
-ferramenta utilizada
-entrada do usuário
-saída gerada

Os logs são armazenados em:
banco/logs.json

# Dataset

Foram utilizados materiais acadêmicos em PDF sobre os seguintes temas:
-Inteligência Artificial
-Machine Learning
-Redes
-Banco de Dados
-Engenharia de Software
-Python
-Estatística
-Mineração de Dados

Os documentos estão armazenados na pasta:
data/


# Estratégia de Chunking:
Foi utilizada divisão em chunks com:
-chunk_size = 500
-chunk_overlap = 50
Essa estratégia foi utilizada para melhorar a busca de informações nos documentos.

# Como Executar

1. Criar ambiente virtual
python -m venv venv

2. Ativar ambiente virtual
Windows:
venv\Scripts\activate

3. Instalar dependências
pip install langchain
pip install langchain-community
pip install langchain-text-splitters
pip install chromadb
pip install sentence-transformers
pip install pypdf
pip install gradio
pip install openai

4. Executar o sistema
python app.py

# Interface:
-O sistema possui interface gráfica desenvolvida utilizando Gradio.

# LLM Utilizada:
-Gemma 12B

# API utilizada:
-from openai import OpenAI

# IAs Utilizadas no Desenvolvimento:
-Copilot

# Diferenciais:
-Interface gráfica utilizando Gradio
-RAG multi-documento
-Tool Calling com LLM
-Busca em múltiplos PDFs
-Registro de logs
-Integração entre materiais e tarefas

----------------------------------------------------------------------------

# Trabalho 2:

Nesta etapa foram adicionadas funcionalidades voltadas ao planejamento de estudos e apoio ao aprendizado do usuário.

## 3.4 Planejamento de Estudos

Foi adicionada a ferramenta 'planejar_estudos', que combina informações da agenda, tarefas e materiais recuperados pelo RAG para montar um plano simples de estudos.

Exemplo de uso:
"Monte um plano de estudos para a prova de IA"

## Melhorias de Aprendizado
# Foram adicionadas duas funcionalidades voltadas ao aprendizado:
## Geração de exercícios:
A ferramenta gerar_exercicios utiliza os materiais recuperados pelo RAG para gerar questões objetivas e discursivas sobre o conteúdo.

Exemplo:
"Gere exercícios sobre machine learning"

## Active Recall
-A ferramenta active_recall propõe perguntas abertas para o estudante responder antes de receber a correção, ajudando na revisão ativa do conteúdo.

Exemplo:
"Faça active recall sobre inteligência artificial"

# Observação sobre a API
-Durante o desenvolvimento do Trabalho 2, o endpoint da API foi alterado pelo professor. O projeto foi atualizado para o novo endpoint informado, porém os testes retornaram erro 401 - Invalid API token. Por isso, as novas funcionalidades foram implementadas no código, mas dependem da liberação de um token válido para execução completa.

## Vídeo de Apresentação
O vídeo de apresentação do projeto está disponível em: https://www.youtube.com/watch?v=nt999xCnSdk

Vídeo complementar (API corrigida e avaliação do sistema): https://www.youtube.com/watch?v=IDhHsHcPJEs