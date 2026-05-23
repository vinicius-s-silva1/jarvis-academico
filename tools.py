from agenda import listar_agenda
from tarefas import listar_tarefas, adicionar_tarefa, concluir_tarefa
from openai import OpenAI
from rag import buscar_material
from logs import salvar_log

client = OpenAI(
    base_url='https://llm.liaufms.org/v1/gemma-3-12b-it',
    api_key='Cxt2ftLF7d3mHS2JdiFqB-eSDAQeZvFATPXPs02lV9A'
)

def escolher_ferramenta(pergunta):

    prompt = f"""
Você é um roteador de ferramentas.

Escolha SOMENTE uma destas ferramentas:

consultar_agenda
listar_tarefas
adicionar_tarefa
concluir_tarefa
buscar_material_rag

Pergunta:
{pergunta}

Responda SOMENTE o nome da ferramenta.
"""

    resp = client.chat.completions.create(
        model='google/gemma-3-12b-it',
        messages=[
            {
                'role': 'user',
                'content': prompt
            }
        ]
    )

    ferramenta = resp.choices[0].message.content.strip()

    return ferramenta

def executar_ferramenta(pergunta):

    ferramenta = escolher_ferramenta(pergunta)

    if "consultar_agenda" in ferramenta:

        saida = listar_agenda()

    elif "listar_tarefas" in ferramenta:

        saida = listar_tarefas()

    elif "adicionar_tarefa" in ferramenta:

        tarefa = pergunta.replace("Adicionar tarefa", "").replace("adicionar tarefa", "").strip()

        if tarefa == "":
            tarefa = pergunta

        saida = adicionar_tarefa(tarefa)

    elif "concluir_tarefa" in ferramenta:

        import re

        numeros = re.findall(r'\d+', pergunta)

        if numeros:
            indice = int(numeros[0])
            saida = concluir_tarefa(indice)
        else:
            saida = "Informe o número da tarefa que deseja concluir."

    elif "buscar_material_rag" in ferramenta:

        contexto = buscar_material(pergunta)

        prompt = f"""
Você é um assistente acadêmico para estudantes.

Use o contexto abaixo como base principal para responder.
Se o contexto estiver incompleto, complemente com conhecimento geral.

Contexto:
{contexto}

Pergunta:
{pergunta}
"""

        resp = client.chat.completions.create(
            model='google/gemma-3-12b-it',
            messages=[
                {
                    'role': 'user',
                    'content': prompt
                }
            ]
        )

        saida = resp.choices[0].message.content

    else:

        saida = "Ferramenta ainda não implementada."

    salvar_log(
        ferramenta,
        pergunta,
        saida
    )

    return f"{ferramenta}\n\n{saida}"