import json

ARQUIVO = "banco/tarefas.json"

def carregar_tarefas():
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

def adicionar_tarefa(tarefa):

    tarefas = carregar_tarefas()

    tarefas.append({
        "tarefa": tarefa,
        "concluida": False
    })

    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(
            tarefas,
            f,
            indent=4,
            ensure_ascii=False
        )

    return "Tarefa adicionada."

def listar_tarefas():

    tarefas = carregar_tarefas()

    if not tarefas:
        return "Sem tarefas."

    texto = ""

    for i, tarefa in enumerate(tarefas):
        status = "✓" if tarefa["concluida"] else "✗"

        texto += f"{i} - {tarefa['tarefa']} [{status}]\n"

    return texto

def concluir_tarefa(indice):

    tarefas = carregar_tarefas()

    tarefas[indice]["concluida"] = True

    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(
            tarefas,
            f,
            indent=4,
            ensure_ascii=False
        )

    return "Tarefa concluída."