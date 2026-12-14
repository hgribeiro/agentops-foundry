"""Leitura e validação da configuração executável de um agente."""

from dataclasses import dataclass
import math
from pathlib import Path
import re
from urllib.parse import urlsplit

import yaml

from agent_foundry.errors import AgentError


@dataclass(frozen=True)
class ModelDefinition:
    name: str
    base_url: str
    api_key_env: str | None
    temperature: float
    timeout_seconds: float


@dataclass(frozen=True)
class AgentDefinition:
    name: str
    version: str
    description: str
    instructions: str
    model: ModelDefinition


def _mapping(value: object, field: str) -> dict:
    if not isinstance(value, dict) or any(not isinstance(key, str) for key in value):
        raise AgentError(f"{field} deve ser um objeto YAML com nomes de campos em texto.")
    return value


def _keys(value: dict, allowed: set[str], field: str) -> None:
    unknown = set(value) - allowed
    if unknown:
        raise AgentError(f"{field} contém campo(s) não suportado(s): {', '.join(sorted(unknown))}.")


def _text(value: object, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise AgentError(f"{field} deve ser um texto não vazio.")
    return value.strip()


def _number(value: object, field: str, minimum: float, maximum: float) -> float:
    if (
        isinstance(value, bool)
        or not isinstance(value, (int, float))
        or not math.isfinite(value)
        or not minimum <= value <= maximum
    ):
        raise AgentError(f"{field} deve ser um número entre {minimum} e {maximum}.")
    return float(value)


def load_agent(path: str | Path) -> AgentDefinition:
    try:
        text = Path(path).read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        raise AgentError(f"Não foi possível ler o arquivo do agente: {exc}.") from exc

    try:
        raw = _mapping(yaml.safe_load(text), "O arquivo do agente")
    except yaml.YAMLError as exc:
        raise AgentError(f"YAML inválido em {path}: {exc}") from exc

    _keys(raw, {"name", "version", "description", "instructions", "model"}, "O agente")
    model = _mapping(raw.get("model"), "model")
    _keys(
        model,
        {"provider", "name", "base_url", "api_key_env", "temperature", "timeout_seconds"},
        "model",
    )
    provider = _text(model.get("provider"), "model.provider")
    if provider != "openai-compatible":
        raise AgentError("model.provider deve ser 'openai-compatible'.")

    base_url = _text(model.get("base_url"), "model.base_url").rstrip("/")
    try:
        parsed_url = urlsplit(base_url)
        # Acessar port também detecta portas inválidas.
        valid_url = parsed_url.port is None or 1 <= parsed_url.port <= 65535
        valid_url = valid_url and bool(parsed_url.hostname)
    except ValueError:
        valid_url = False
    if (
        not valid_url
        or parsed_url.scheme not in {"http", "https"}
        or parsed_url.username is not None
        or parsed_url.password is not None
        or parsed_url.query
        or parsed_url.fragment
    ):
        raise AgentError("model.base_url deve ser uma URL HTTP(S) válida, sem credenciais ou parâmetros.")

    if "api_key_env" not in model:
        raise AgentError("Informe model.api_key_env ou use null para um provedor sem chave.")
    api_key_env = model["api_key_env"]
    if api_key_env is not None:
        api_key_env = _text(api_key_env, "model.api_key_env")
        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", api_key_env):
            raise AgentError("model.api_key_env deve conter o nome de uma variável de ambiente.")

    return AgentDefinition(
        name=_text(raw.get("name"), "name"),
        version=_text(raw.get("version"), "version"),
        description=_text(raw.get("description"), "description"),
        instructions=_text(raw.get("instructions"), "instructions"),
        model=ModelDefinition(
            name=_text(model.get("name"), "model.name"),
            base_url=base_url,
            api_key_env=api_key_env,
            temperature=_number(model.get("temperature", 0.2), "model.temperature", 0, 2),
            timeout_seconds=_number(model.get("timeout_seconds", 60), "model.timeout_seconds", 1, 600),
        ),
    )
