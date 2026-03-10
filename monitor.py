import requests
import time
import os
import json
from datetime import datetime

WEBHOOK_N8N = os.getenv("WEBHOOK_N8N", "https://n8n-n8n.waaqcw.easypanel.host/webhook/evolution-alert")
CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL", "60"))

# Ambientes carregados via variável de ambiente ou fallback hardcoded
def carregar_ambientes():
    env_ambientes = os.getenv("AMBIENTES_JSON")
    if env_ambientes:
        return json.loads(env_ambientes)

    return [
        {
            "nome": "Ambiente ECL",
            "url": "https://evolution-evolution-api.waaqcw.easypanel.host",
            "apikey": "429683C4C977415CAAFCCE10F7D57E11"
        },
        {
            "nome": "Ambiente Linked",
            "url": "https://evolution-evolution-api.hvifc9.easypanel.host",
            "apikey": "429683C4C977415CAAFCCE10F7D57E11"
        },
        {
            "nome": "Ambiente RR França",
            "url": "https://evolution-evolution-api.dvlc7p.easypanel.host",
            "apikey": "429683C4C977415CAAFCCE10F7D57E11"
        },
        {
            "nome": "Ambiente Pillar",
            "url": "https://evolution-evolution-api.vrabqs.easypanel.host",
            "apikey": "429683C4C977415CAAFCCE10F7D57E11"
        },
        {
            "nome": "Ambiente Dr Carol",
            "url": "https://evolution-evolution-api.wz7hqa.easypanel.host",
            "apikey": "429683C4C977415CAAFCCE10F7D57E11"
        }
    ]


estado_anterior = {}


def enviar_alerta(instancia, numero, ambiente, status):
    payload = {
        "ambiente": ambiente,
        "instancia": instancia,
        "numero": numero,
        "status": status,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    try:
        r = requests.post(WEBHOOK_N8N, json=payload, timeout=10)
        print(f"[ALERTA ENVIADO] {instancia} -> status: {status} | resposta: {r.status_code}")
    except Exception as e:
        print("Erro ao enviar alerta:", e)


def verificar_instancias():
    global estado_anterior
    AMBIENTES = carregar_ambientes()

    for ambiente in AMBIENTES:
        headers = {"apikey": ambiente["apikey"]}
        url = f"{ambiente['url']}/instance/fetchInstances"

        try:
            r = requests.get(url, headers=headers, timeout=15)

            if r.status_code != 200:
                print(f"[ERRO API] {ambiente['nome']} -> HTTP {r.status_code}")
                continue

            instancias = r.json()

            for i in instancias:
                nome = i.get("name")
                numero = i.get("number", "desconhecido")
                status = i.get("connectionStatus", "desconhecido")
                chave = f"{ambiente['nome']}_{nome}"

                if chave not in estado_anterior:
                    estado_anterior[chave] = status
                    print(f"[INIT] {ambiente['nome']} | {nome} ({numero}) -> {status}")

                if estado_anterior[chave] == "open" and status != "open":
                    print(f"[ALERTA] {nome} caiu em {ambiente['nome']} (status: {status})")
                    enviar_alerta(nome, numero, ambiente["nome"], status)

                estado_anterior[chave] = status

        except Exception as e:
            print(f"[ERRO] Ambiente: {ambiente['nome']} -> {e}")


def main():
    print(f"[START] Monitor Evolution iniciado | Intervalo: {CHECK_INTERVAL}s")
    print(f"[WEBHOOK] {WEBHOOK_N8N}")

    while True:
        print(f"\n[CHECK] {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        verificar_instancias()
        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    main()
