from openai import OpenAI
from rag import buscar_material
import gradio as gr
from tools import executar_ferramenta

client = OpenAI(
    base_url='https://llm.liaufms.org/v1/gemma-3-12b-it',
    api_key='Cxt2ftLF7d3mHS2JdiFqB-eSDAQeZvFATPXPs02lV9A'
)

def perguntar_gemma(pergunta):

    resp = client.chat.completions.create(
        model='google/gemma-3-12b-it',
        messages=[
            {
                'role': 'user',
                'content': pergunta
            }
        ]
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
        model='google/gemma-3-12b-it',
        messages=[
            {
                'role': 'user',
                'content': prompt
            }
        ]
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