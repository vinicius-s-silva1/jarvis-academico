import json

ARQUIVO = "banco/agenda.json"

def carregar_agenda():
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

def listar_agenda():
    agenda = carregar_agenda()

    if not agenda:
        return "Agenda vazia."

    texto = ""

    for item in agenda:
        texto += f"{item['data']} - {item['evento']}\n"

    return texto

def adicionar_evento(data, evento):

    agenda = carregar_agenda()

    agenda.append({
        "data": data,
        "evento": evento
    })

    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(
            agenda,
            f,
            indent=4,
            ensure_ascii=False
        )

    return "Evento adicionado."