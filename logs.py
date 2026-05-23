import json
from datetime import datetime

ARQUIVO = "banco/logs.json"

def salvar_log(ferramenta, entrada, saida):

    try:
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            logs = json.load(f)
    except:
        logs = []

    logs.append({
        "data": str(datetime.now()),
        "ferramenta": ferramenta,
        "entrada": entrada,
        "saida": str(saida)
    })

    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(
            logs,
            f,
            indent=4,
            ensure_ascii=False
        )