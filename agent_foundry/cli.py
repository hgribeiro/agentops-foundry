"""Interface de linha de comando para execução local."""

import argparse
from pathlib import Path
import sys

from agent_foundry.definition import load_agent
from agent_foundry.errors import AgentError
from agent_foundry.runtime import run_agent


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="agent-foundry", description="Execute um agente definido em YAML.")
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser("run", help="Executa uma tarefa com um agente")
    run.add_argument("agent_yaml", help="Caminho para o YAML do agente")
    inputs = run.add_mutually_exclusive_group(required=True)
    inputs.add_argument("--input", "-i", help="Tarefa ou história para o agente")
    inputs.add_argument("--input-file", "-f", help="Arquivo UTF-8 com a tarefa; use - para stdin")
    args = parser.parse_args(argv)

    try:
        agent = load_agent(args.agent_yaml)
        if args.input is not None:
            task = args.input
        elif args.input_file == "-":
            task = sys.stdin.read()
        else:
            try:
                task = Path(args.input_file).read_text(encoding="utf-8")
            except (OSError, UnicodeError) as exc:
                raise AgentError(f"Não foi possível ler a tarefa: {exc}.") from exc
        print(run_agent(agent, task))
    except AgentError as exc:
        print(f"Erro: {exc}", file=sys.stderr)
        return 1
    return 0
