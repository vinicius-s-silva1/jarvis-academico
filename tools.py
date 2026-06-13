from agenda import listar_agenda
from tarefas import listar_tarefas, adicionar_tarefa, concluir_tarefa
from openai import OpenAI
from rag import buscar_material
from logs import salvar_log

client = OpenAI(
    base_url='https://llm.liaufms.org/v1/qwen2-5-14b-instruct-awq',
    api_key='REIkURcI7rTTqsTwlJi8MrgnKFw0iqky7Ezh7hH-l-k'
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
planejar_estudos
gerar_exercicios
active_recall

Pergunta:
{pergunta}

Responda SOMENTE o nome da ferramenta.
"""

    resp = client.chat.completions.create(
        model='Qwen/Qwen2.5-14B-Instruct-AWQ',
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
            model='Qwen/Qwen2.5-14B-Instruct-AWQ',
            messages=[
                {
                    'role': 'user',
                    'content': prompt
                }
            ]
        )

        saida = resp.choices[0].message.content

    elif "planejar_estudos" in ferramenta:

        agenda = listar_agenda()
        tarefas = listar_tarefas()
        contexto = buscar_material(pergunta)

        prompt = f"""
Você é um assistente acadêmico.

Monte um plano de estudos simples e prático para o estudante,
combinando agenda, tarefas e materiais recuperados.

Agenda:
{agenda}

Tarefas:
{tarefas}

Materiais recuperados:
{contexto}

Pedido do usuário:
{pergunta}

Responda com:
1. prioridade principal
2. plano para hoje
3. plano para os próximos dias
4. materiais que devem ser revisados
"""

        resp = client.chat.completions.create(
            model='Qwen/Qwen2.5-14B-Instruct-AWQ',
            messages=[
                {
                    'role': 'user',
                    'content': prompt
                }
            ]
        )

        saida = resp.choices[0].message.content

    elif "gerar_exercicios" in ferramenta:

        contexto = buscar_material(pergunta)

        prompt = f"""
Você é um assistente acadêmico.

Com base nos materiais recuperados abaixo, gere exercícios para o estudante praticar.

Materiais recuperados:
{contexto}

Pedido do usuário:
{pergunta}

Gere:
1. 5 questões objetivas
2. 2 questões discursivas
3. gabarito ao final
"""

        resp = client.chat.completions.create(
            model='Qwen/Qwen2.5-14B-Instruct-AWQ',
            messages=[
                {
                    'role': 'user',
                    'content': prompt
                }
            ]
        )

        saida = resp.choices[0].message.content

    elif "active_recall" in ferramenta:

        contexto = buscar_material(pergunta)

        prompt = f"""
Você é um assistente acadêmico.

Crie uma atividade de Active Recall para o estudante revisar o conteúdo.

Materiais recuperados:
{contexto}

Pedido do usuário:
{pergunta}

Faça assim:
1. Explique rapidamente o tema.
2. Faça 3 perguntas abertas para o estudante responder.
3. Não entregue as respostas imediatamente.
4. Oriente o estudante a responder primeiro e depois pedir correção.
"""

        resp = client.chat.completions.create(
            model='Qwen/Qwen2.5-14B-Instruct-AWQ',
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