# Desafio Técnico: Network Discovery API (PFTO)

Este projeto implementa uma API REST com FastAPI para automatizar a documentação da infraestrutura de rede, integrando-se ao NetBox.

## AVISO IMPORTANTE: Prazo de Entrega

Esta solução foi desenvolvida em um prazo extremamente curto (aprox. 1h30). O foco foi demonstrar a arquitetura da solução (Docker Compose) e a lógica de programação (FastAPI + Pynetbox).

Devido ao tempo:
* A lógica de *atualização* de dispositivos existentes foi priorizada sobre a *criação* detalhada (alguns IDs podem estar 'hardcoded' ou simplificados).
* O tratamento de erros é funcional, mas básico.
* O histórico de commits não é granular.

## Como Executar

1.  Certifique-se de ter o Docker e o Docker Compose instalados e em execução.
2.  Clone o repositório.
3.  Execute na raiz do projeto:
    ```bash
    docker compose up -d
    ```

## Acesso

* **NetBox UI:** `http://localhost:8080`
    * (Login inicial: `admin` / `admin`)
* **Sua API:** `http://localhost:8000`
    * (Docs: `http://localhost:8000/docs`)

## Como Usar a API

1.  **Importante:** Após o primeiro login no NetBox, vá em `Admin` > `API` > `Tokens` e crie um token.
2.  Copie o valor do token e cole no arquivo `main.py`, na variável `NETBOX_TOKEN`.
3.  **Reinicie a API** para carregar o token:
    ```bash
    docker compose restart your-api
    ```
4.  Execute a descoberta:

```bash
curl -X POST http://localhost:8000/api/v1/discover \
-H "Content-Type: application/json" \
-d '{"ip_range": "1C"}'