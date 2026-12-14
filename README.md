# AgentOps Foundry

Primeiro passo do [PRD](prd.md): executar localmente um agente descrito em YAML.
O exemplo é o **Squad Tech Lead**, que recebe uma história, aponta dúvidas e
propõe cenários BDD para revisão humana.

## Executar

Requisitos: Python 3.10 ou superior, acesso ao provedor configurado e, para o
exemplo abaixo, uma chave da API da OpenAI. O uso da API pode gerar cobranças;
a assinatura do ChatGPT não é uma chave de API.

No Linux, macOS ou WSL:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
export OPENAI_API_KEY="sua-chave-aqui"

agent-foundry run agents/squad-tech-lead/agent.yaml \
  --input "Como cliente, quero cancelar um pedido antes do preparo."
```

No PowerShell, crie o ambiente com `py -m venv .venv`, ative com
`.venv\Scripts\Activate.ps1`, instale com `python -m pip install -e .` e
defina a chave com `$env:OPENAI_API_KEY = "sua-chave-aqui"`. O mesmo comando
`agent-foundry run ...` funciona em seguida.

O comando lê o YAML, envia as instruções e a história ao modelo configurado e
imprime a resposta do provedor. A chave fica na variável de ambiente, não no
YAML. O caminho do arquivo é relativo ao diretório em que o comando é executado.

Para uma história maior, use `--input-file historia.txt`, ou envie pela entrada
padrão com `--input-file -`. Também é possível executar sem o atalho instalado:
`python -m agent_foundry run agents/squad-tech-lead/agent.yaml --input "..."`,
desde que as dependências estejam instaladas e o comando seja executado na raiz
do repositório.

## Definição do agente

O arquivo [agent.yaml](agents/squad-tech-lead/agent.yaml) é a fonte de nome,
versão, descrição, instruções, modelo, endpoint e parâmetros da execução. Copie
e edite esse arquivo para criar outro agente. Campos desconhecidos são rejeitados
para evitar que uma configuração pareça funcionar sem ser usada.

- `name`, `version` e `description`: identificação do agente.
- `instructions`: mensagem de sistema enviada em cada execução.
- `model.provider`: atualmente, apenas `openai-compatible`.
- `model.name`: nome do modelo aceito pelo provedor.
- `model.base_url`: endereço base da API, sem `/chat/completions`.
- `model.api_key_env`: nome da variável com a chave, ou `null` se a API não
  exigir autenticação. O valor da chave nunca deve ser incluído no YAML.
- `model.temperature`: número de 0 a 2; padrão `0.2`.
- `model.timeout_seconds`: tempo limite da chamada, entre 1 e 600; padrão `60`.

Por exemplo, para um Ollama já instalado e em execução na mesma máquina, com o
modelo `llama3.2` previamente baixado, substitua a seção `model` por:

```yaml
model:
  provider: openai-compatible
  name: llama3.2
  base_url: http://localhost:11434/v1
  api_key_env: null
  temperature: 0.2
  timeout_seconds: 120
```

Outros provedores podem ser usados se implementarem o endpoint
`POST /chat/completions` e retornarem `choices[0].message.content` em texto.
Configure a URL, o nome do modelo e a variável de chave do próprio provedor.

Cada comando faz uma chamada ao modelo. Ainda não há histórico de conversas,
tools, recuperação de arquivos, validação de Gherkin, aprovação de baseline ou
orquestração em múltiplas etapas. O texto gerado é uma proposta, não uma
aprovação ou prova de que os cenários foram executados.

## Testes

```bash
python -m unittest discover -s tests -v
```

Os testes de integração iniciam um provedor HTTP simulado local e verificam a
requisição, as instruções, a tarefa, a resposta e os erros. Eles não chamam um
modelo real nem exigem chave.
