from openai import OpenAI
from rag import buscar_material
import gradio as gr
from tools import executar_ferramenta

client = OpenAI(
    base_url='https://llm.liaufms.org/v1/qwen2-5-14b-instruct-awq',
    api_key='REIkURcI7rTTqsTwlJi8MrgnKFw0iqky7Ezh7hH-l-k'
)

def perguntar_gemma(pergunta):

    resp = client.chat.completions.create(
        model='Qwen/Qwen2.5-14B-Instruct-AWQ',
        messages=[
            {
                'role': 'user',
                'content': 'Hi'
            }
        ],
    )

    return resp.choices[0].message.content

def perguntar_material(pergunta):

    contexto = buscar_material(pergunta)

    prompt = f"""
Você é um assistente acadêmico para estudantes.

Use o contexto abaixo como base principal para responder.
Se o contexto estiver incompleto, explique com cuidado usando conhecimento geral,
mas deixe claro que a resposta foi complementada.

Responda de forma clara, objetiva e didática.

Contexto:
{contexto}

Pergunta do usuário:
{pergunta}
"""

    resp = client.chat.completions.create(
        model='Qwen/Qwen2.5-14B-Instruct-AWQ',
        messages=[
            {
                'role': 'user',
                'content': 'Hi'
            }
        ],
    )

    return resp.choices[0].message.content

def chat(mensagem):

    resposta = executar_ferramenta(mensagem)

    return resposta


if __name__ == "__main__":

    tela = gr.Interface(
        fn=chat,
        inputs="text",
        outputs="text",
        title="JARVIS Acadêmico",
        description="Assistente inteligente para estudantes usando RAG, Tool Calling e Gemma 12B."
    )

    tela.launch()