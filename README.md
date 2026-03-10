# Evolution Monitor

Monitor de instâncias Evolution API que detecta quedas de conexão e envia alertas via webhook para o n8n.

## Como funciona

- A cada 60 segundos (configurável), consulta todos os ambientes cadastrados
- Detecta quando uma instância muda de `open` para qualquer outro status
- Envia um alerta via POST para o webhook do n8n com os dados da instância

## Variáveis de Ambiente

| Variável | Descrição | Padrão |
|---|---|---|
| `WEBHOOK_N8N` | URL do webhook n8n para receber alertas | URL padrão no código |
| `CHECK_INTERVAL` | Intervalo de verificação em segundos | `60` |
| `AMBIENTES_JSON` | JSON com lista de ambientes (opcional, substitui o padrão) | — |

### Exemplo de `AMBIENTES_JSON`

```json
[
  {
    "nome": "Meu Ambiente",
    "url": "https://minha-evolution-api.exemplo.com",
    "apikey": "MINHA_API_KEY"
  }
]
```

## Deploy no EasyPanel

1. Crie um novo serviço do tipo **App**
2. Aponte para este repositório GitHub
3. EasyPanel detectará o `Dockerfile` automaticamente
4. Configure as variáveis de ambiente na aba **Environment**:
   - `WEBHOOK_N8N` → URL do seu webhook n8n
   - `CHECK_INTERVAL` → `60` (ou o intervalo desejado)
5. Faça o deploy

## Payload do Alerta

```json
{
  "ambiente": "Ambiente ECL",
  "instancia": "nome-da-instancia",
  "numero": "5511999999999",
  "status": "close",
  "timestamp": "2026-03-10 14:30:00"
}
```

## Execução local

```bash
pip install -r requirements.txt
python monitor.py
```
