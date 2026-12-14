"""Executa uma solicitação usando a API Chat Completions compatível com OpenAI."""

import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from agent_foundry.definition import AgentDefinition
from agent_foundry.errors import AgentError


def run_agent(agent: AgentDefinition, task: str) -> str:
    if not task.strip():
        raise AgentError("A tarefa do agente não pode estar vazia.")

    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    if agent.model.api_key_env is not None:
        key = os.environ.get(agent.model.api_key_env, "").strip()
        if not key:
            raise AgentError(f"Defina a variável de ambiente {agent.model.api_key_env} antes de executar.")
        if not key.isascii() or any(char.isspace() for char in key):
            raise AgentError(f"A variável {agent.model.api_key_env} contém uma chave inválida.")
        headers["Authorization"] = f"Bearer {key}"

    body = json.dumps(
        {
            "model": agent.model.name,
            "temperature": agent.model.temperature,
            "messages": [
                {"role": "system", "content": agent.instructions},
                {"role": "user", "content": task},
            ],
        },
        ensure_ascii=False,
    ).encode("utf-8")
    request = Request(
        f"{agent.model.base_url}/chat/completions", data=body, headers=headers, method="POST"
    )

    try:
        with urlopen(request, timeout=agent.model.timeout_seconds) as response:
            result = json.load(response)
    except HTTPError as exc:
        # O corpo do erro do provedor pode conter dados da solicitação ou segredos.
        raise AgentError(f"O provedor retornou HTTP {exc.code}. Verifique modelo, chave e endpoint.") from exc
    except (URLError, TimeoutError, OSError) as exc:
        raise AgentError("Não foi possível conectar ao provedor ou a chamada excedeu o tempo limite.") from exc
    except (json.JSONDecodeError, UnicodeError) as exc:
        raise AgentError("O provedor retornou uma resposta que não é JSON válido.") from exc

    try:
        content = result["choices"][0]["message"]["content"]
    except (TypeError, KeyError, IndexError) as exc:
        raise AgentError("O provedor não retornou uma resposta de texto no formato esperado.") from exc
    if not isinstance(content, str) or not content.strip():
        raise AgentError("O provedor não retornou uma resposta de texto no formato esperado.")
    return content.strip()
