# PRD — AgentOps Foundry com Squad Tech Lead Agent e BDD

**Versão:** 1.0  
**Status:** Proposta para implementação  
**Data:** 17 de agosto de 2026  
**Horizonte do MVP:** 10–12 semanas  

## 1. Resumo executivo

O **AgentOps Foundry** é uma Internal Developer Platform (IDP) self-service para criar, avaliar, publicar e operar agentes de IA de forma segura e observável.

O primeiro caso de uso da plataforma será o **Squad Tech Lead Agent**, um agente que apoia a squad durante planejamento, construção, testes, revisão e operação de software. Seu fluxo principal será orientado por **Behavior-Driven Development (BDD)**: requisitos são transformados em comportamentos verificáveis, implementados pela equipe e validados por testes automatizados com evidências rastreáveis.

O agente não substitui o Tech Lead nem decide sozinho sobre mudanças críticas. Ele atua como copiloto técnico, guardião da especificação e coordenador do ciclo **requisito → cenário BDD → implementação → teste → evidência**.

## 2. Problema

Squads de software frequentemente enfrentam:

- requisitos ambíguos ou incompletos;
- critérios de aceite que não são executáveis;
- divergência entre produto, testes e implementação;
- decisões arquiteturais esquecidas durante a entrega;
- testes produzidos tarde demais;
- revisões de PR sem contexto do requisito original;
- baixa rastreabilidade entre história, código, testes e deploy;
- documentação desatualizada;
- dificuldade para medir a qualidade de agentes de IA em produção.

Ferramentas isoladas podem gerar código ou testes, mas normalmente não mantêm o vínculo entre intenção de negócio, arquitetura, execução e evidência.

## 3. Visão do produto

Permitir que uma squad desenvolva software por meio de especificações comportamentais verificáveis, enquanto um agente contextualizado acompanha cada etapa, identifica lacunas, propõe testes, revisa mudanças e registra evidências.

O projeto deve demonstrar duas capacidades distintas:

1. **Plataforma:** o AgentOps Foundry cria e opera agentes reutilizáveis com runtime, RAG, tools, evals, segurança e observabilidade.
2. **Caso de uso:** o Squad Tech Lead Agent usa essas capacidades para apoiar uma squad que trabalha com BDD.

## 4. Objetivos

### 4.1 Objetivos do produto

- transformar requisitos em cenários BDD claros, revisáveis e executáveis;
- antecipar ambiguidades antes da implementação;
- manter rastreabilidade ponta a ponta;
- reduzir retrabalho em refinamentos e revisões;
- ampliar cobertura de comportamentos críticos;
- produzir evidências técnicas para cada entrega;
- validar o AgentOps Foundry por meio de um cliente zero realista.

### 4.2 Objetivos de engenharia e portfólio

- demonstrar Kotlin/Spring Boot no Control Plane;
- demonstrar Python/LangGraph no Agent Runtime;
- integrar RAG, memória, MCP, evals e human-in-the-loop;
- aplicar BDD em backend, agentes e plataforma;
- demonstrar OpenTelemetry, resiliência, segurança e CI/CD;
- publicar uma arquitetura executável localmente e implantável em AWS/Kubernetes;
- produzir ADRs, dashboards, relatórios de eval e evidências de testes.

## 5. Não objetivos do MVP

- substituir Tech Lead, QA, Product Owner ou desenvolvedores;
- fazer merge automático em branches protegidas;
- executar alterações destrutivas ou comandos arbitrários;
- realizar deploy ou rollback de produção sem aprovação;
- gerar toda a implementação de forma autônoma;
- suportar qualquer linguagem, framework ou ferramenta desde o primeiro release;
- oferecer marketplace público, billing real ou operação multi-região ativa-ativa;
- usar quantidade de testes gerados como substituto de qualidade.

## 6. Personas

### Desenvolvedor

Quer entender o comportamento esperado, implementar com segurança e receber feedback contextualizado antes da revisão humana.

### Tech Lead

Quer garantir coerência arquitetural, riscos visíveis, qualidade e rastreabilidade sem se tornar gargalo.

### QA/SDET

Quer participar da definição dos exemplos, identificar cenários ausentes e reutilizar a especificação como teste automatizado.

### Product Owner

Quer expressar resultados do negócio por exemplos compreensíveis e validar critérios de aceite antes da implementação.

### Platform Engineer

Quer oferecer um caminho seguro e padronizado para criação, publicação e operação de agentes.

## 7. Princípios

1. **BDD é colaboração, não apenas sintaxe Gherkin.**
2. **A especificação aprovada é a fonte do comportamento esperado.**
3. **O agente sempre deve apresentar evidências e incertezas.**
4. **Qualidade é avaliada antes da publicação.**
5. **Efeitos colaterais exigem autorização proporcional ao risco.**
6. **Todo resultado relevante deve ser rastreável.**
7. **A plataforma deve ser genérica; regras da squad pertencem ao agente.**
8. **Custo, latência e qualidade são métricas de primeira classe.**

## 8. Escopo funcional

### 8.1 AgentOps Foundry — capacidades da plataforma

### Gerenciamento de agentes

- criar agente a partir de template;
- versionar prompt, grafo, tools, conhecimento, políticas e modelos;
- comparar versões;
- promover versão entre ambientes;
- executar canário e rollback;
- registrar autoria, aprovação e histórico.

### Runtime e orquestração

- executar fluxos multi-step em LangGraph;
- persistir estado e checkpoints;
- suportar interrupção e retomada para aprovação humana;
- realizar retry seguro e idempotente;
- aplicar timeout, circuit breaker, fallback e limites de concorrência;
- transmitir eventos da execução ao portal.

### Model Gateway

- abstrair provedores e modelos;
- configurar roteamento e fallback;
- contabilizar tokens, latência e custo;
- aplicar quotas, cache e políticas por agente;
- registrar versão do modelo usada em cada execução.

### MCP Gateway e tools

- registrar MCP servers e tools;
- autorizar tool por agente, papel e ambiente;
- classificar tools como leitura, escrita ou ação crítica;
- validar schema de entrada e saída;
- exigir aprovação para efeitos colaterais;
- auditar todas as chamadas.

### RAG e memória

- indexar código, ADRs, OpenAPI, AsyncAPI, documentação e padrões;
- executar busca híbrida e reranking;
- devolver citações para as fontes utilizadas;
- separar memória organizacional, da squad e da execução;
- impedir que uma conversa se torne regra oficial sem aprovação.

### Evals e qualidade

- manter datasets versionados;
- executar testes determinísticos e avaliações por modelo;
- medir grounding, completude, precisão e segurança;
- comparar versões do agente;
- bloquear publicação quando quality gates falharem;
- monitorar regressões após o deploy.

### Observabilidade e segurança

- traces OpenTelemetry ponta a ponta;
- métricas de qualidade, latência, tokens, custo e falhas;
- auditoria de prompts, tools, aprovações e resultados;
- RBAC/OIDC e workload identity;
- secrets fora de prompts, logs e datasets;
- políticas para PII, prompt injection e exfiltração;
- retenção e mascaramento configuráveis.

### 8.2 Squad Tech Lead Agent — capacidades do caso de uso

### Discovery e refinamento assistido

O agente deve:

- receber história, regra de negócio ou problema;
- recuperar contexto de domínio e arquitetura;
- identificar termos vagos, contradições e casos ausentes;
- propor perguntas para a sessão de discovery;
- produzir exemplos concretos de sucesso, erro e fronteira;
- separar regra de negócio de detalhe técnico.

### Geração e revisão de cenários BDD

O agente deve:

- gerar rascunhos em Gherkin;
- verificar linguagem de domínio;
- evitar cenários acoplados à interface quando isso não for necessário;
- detectar duplicidade ou contradição;
- sugerir tabelas de exemplos;
- relacionar cada cenário a uma regra de negócio;
- submeter cenários à aprovação humana antes de marcá-los como baseline.

Exemplo:

```gherkin
Feature: Cancelamento de pedido

  Rule: Um pedido só pode ser cancelado antes do início do preparo

  Scenario: Cancelar pedido confirmado
    Given que o pedido está confirmado
    And o preparo ainda não foi iniciado
    When o cliente solicitar o cancelamento
    Then o pedido deve ser marcado como cancelado
    And o evento "PedidoCancelado" deve ser publicado uma única vez

  Scenario: Recusar cancelamento após o início do preparo
    Given que o preparo do pedido foi iniciado
    When o cliente solicitar o cancelamento
    Then o cancelamento deve ser recusado
    And o motivo deve informar que o preparo já começou
```

### Planejamento técnico

Após aprovação dos comportamentos, o agente deve:

- identificar serviços, APIs, eventos e bancos impactados;
- consultar ADRs e padrões;
- propor tarefas técnicas;
- definir estratégia de testes por camada;
- apontar riscos de consistência, segurança e operação;
- recomendar observabilidade;
- sugerir ADR quando surgir uma decisão arquitetural relevante.

### Construção assistida

O agente poderá:

- gerar esqueletos de testes a partir dos cenários aprovados;
- propor step definitions;
- criar rascunhos de contratos e fixtures;
- apontar a menor implementação capaz de satisfazer o cenário;
- analisar falhas de teste e sugerir hipóteses;
- preparar patches ou PRs, sempre sujeitos à revisão humana.

O agente não deve alterar o cenário aprovado apenas para fazer o teste passar. Mudanças de comportamento devem retornar ao fluxo de aprovação.

### Revisão de Pull Request

O agente deve comparar:

- requisito original;
- baseline BDD aprovado;
- plano técnico;
- diff da PR;
- testes adicionados;
- contratos e ADRs;
- resultado do CI.

Os apontamentos serão classificados como `bloqueante`, `importante`, `sugestão` ou `pergunta`, sempre com evidência. Comentários oficiais na PR exigem aprovação no MVP.

### Evidência e rastreabilidade

Para cada entrega, o agente deve produzir um **Delivery Evidence Report** com:

- história e versão da especificação;
- cenários aprovados;
- testes relacionados e seus resultados;
- commit e PR;
- alterações de contrato;
- ADRs consultadas ou criadas;
- riscos aceitos;
- evidências de observabilidade;
- aprovações humanas;
- status final dos quality gates.

### Incidentes

O modo Incident Copilot permanece como especialidade do Tech Lead Agent:

- correlacionar alerta, traces e último deploy;
- consultar runbooks e mudanças recentes;
- formular hipóteses e próximos diagnósticos;
- relacionar o incidente a cenários BDD ausentes;
- propor um novo cenário de regressão;
- preparar post-mortem;
- exigir aprovação para rollback ou ação em ambiente.

## 9. Fluxo principal: spec-to-evidence

1. PO, Tech Lead, QA ou desenvolvedor registra a história.
2. O agente recupera contexto e executa análise de ambiguidades.
3. A squad realiza discovery por exemplos.
4. O agente gera o rascunho Gherkin.
5. Uma pessoa aprova o baseline comportamental.
6. O agente gera plano técnico e estratégia de testes.
7. A implementação e os testes são produzidos pela squad, com assistência opcional.
8. O CI executa testes e publica resultados.
9. O agente revisa a PR contra a especificação aprovada.
10. Quality gates determinísticos e avaliações do agente são executados.
11. O agente gera o Delivery Evidence Report.
12. Uma pessoa aprova merge e promoção.
13. Após o deploy, traces e métricas validam o comportamento em execução.

## 10. Arquitetura proposta

### Control Plane — Kotlin 21 e Spring Boot

Responsável por:

- API e catálogo de agentes;
- versões e configurações;
- workflows de aprovação;
- cadastro de squads, projetos e ambientes;
- datasets e execuções de eval;
- políticas, RBAC e auditoria;
- releases, canário e rollback;
- emissão de eventos de domínio.

Arquitetura recomendada: Hexagonal/Clean Architecture, PostgreSQL, Kafka e outbox transacional.

### Data Plane — Python

Responsável por:

- execução dos grafos LangGraph;
- recuperação de contexto;
- chamadas aos modelos e tools;
- checkpoints e human-in-the-loop;
- produção de traces e resultados estruturados.

### Dados e infraestrutura

- PostgreSQL: metadados, versões, aprovações e auditoria;
- pgvector: embeddings e recuperação semântica;
- Redis: cache, locks e estado efêmero;
- object storage: datasets, relatórios e artefatos;
- Kafka: eventos de workflow, eval e integração;
- OpenTelemetry + Langfuse: observabilidade GenAI;
- Kubernetes/Helm/EKS: execução e isolamento;
- Terraform: infraestrutura reproduzível.

### Integrações iniciais

- repositório Git;
- CI/CD;
- arquivos Gherkin;
- Markdown/ADRs;
- OpenAPI e AsyncAPI;
- resultados de testes JUnit/Cucumber;
- traces OpenTelemetry.

## 11. Modelo conceitual

Entidades principais:

- `AgentDefinition`;
- `AgentVersion`;
- `AgentRelease`;
- `Squad`;
- `Project`;
- `Specification`;
- `SpecificationVersion`;
- `Feature`;
- `Rule`;
- `Scenario`;
- `Example`;
- `TestEvidence`;
- `PullRequestReview`;
- `Approval`;
- `ToolDefinition`;
- `KnowledgeSource`;
- `EvalDataset`;
- `EvalRun`;
- `AgentExecution`;
- `DeliveryEvidenceReport`.

Relação de rastreabilidade mínima:

`Story → SpecificationVersion → Scenario → Test → Commit → Pull Request → Build → Release → Trace`

## 12. Requisitos funcionais do MVP

### RF-01 — Criar e versionar agente

O usuário deve criar o Squad Tech Lead Agent a partir de um template e publicar versões distintas de prompt, grafo, tools e políticas.

### RF-02 — Ingerir contexto

O sistema deve indexar ao menos um repositório, ADRs e um contrato OpenAPI, preservando origem e versão.

### RF-03 — Criar especificação BDD

O usuário deve cadastrar uma história e receber análise de ambiguidades e rascunho Gherkin.

### RF-04 — Aprovar baseline

Somente usuário autorizado deve marcar uma versão da especificação como aprovada.

### RF-05 — Gerar estratégia de teste

O agente deve associar cenários a testes unitários, integração, contrato ou ponta a ponta.

### RF-06 — Importar resultados

O sistema deve receber resultado do CI e associá-lo a cenário, commit e build.

### RF-07 — Revisar PR

O agente deve comparar o diff e os testes com a especificação aprovada e produzir apontamentos estruturados.

### RF-08 — Executar evals

O sistema deve comparar versões do agente usando dataset versionado e quality gates.

### RF-09 — Exigir aprovação

Ações de escrita ou efeitos colaterais devem interromper o grafo até decisão humana.

### RF-10 — Gerar evidência

O sistema deve gerar um relatório consolidado de entrega e manter links entre todos os artefatos.

### RF-11 — Observar execução

O portal deve exibir trace, nós do grafo, tools chamadas, citações, tokens, custo, latência e falhas.

### RF-12 — Rollback do agente

O operador deve reverter uma versão do agente sem apagar seu histórico.

## 13. Requisitos não funcionais

### Disponibilidade e confiabilidade

- disponibilidade mensal do Control Plane no MVP: 99,5%;
- execuções devem ser idempotentes por `executionId`;
- chamadas externas devem possuir timeout;
- retries apenas para falhas elegíveis;
- chamadas de escrita devem usar chave de idempotência;
- checkpoints devem permitir retomada após aprovação ou falha transitória.

### Performance

- API do Control Plane: p95 abaixo de 500 ms, excluindo operações assíncronas;
- início de execução do agente: p95 abaixo de 3 s;
- feedback parcial transmitido ao usuário durante tarefas longas;
- orçamento de latência e custo configurável por tipo de fluxo.

### Segurança

- princípio do menor privilégio;
- isolamento por squad e ambiente;
- secrets em secret manager;
- conteúdo recuperado tratado como dado não confiável;
- sanitização contra prompt injection;
- redaction de PII;
- logs de auditoria imutáveis para ações críticas;
- execução de código, se adicionada futuramente, somente em sandbox isolado.

### Portabilidade

- suporte a mais de um provedor de modelo por meio do Model Gateway;
- execução local com Docker Compose;
- publicação em Kubernetes sem alteração do código da aplicação.

## 14. Estratégia BDD do próprio produto

O AgentOps Foundry também será construído com BDD. Os cenários executáveis devem se concentrar em comportamento de negócio e limites entre componentes.

### Pirâmide de testes

- **Testes de domínio:** regras de versão, aprovação, promoção e autorização;
- **Testes de aplicação:** casos de uso do Control Plane com ports simulados;
- **Testes de integração:** PostgreSQL, Kafka, Redis, pgvector e outbox via Testcontainers;
- **Testes de contrato:** Control Plane ↔ Runtime, eventos Kafka, MCP e APIs externas;
- **Testes BDD de componente:** API completa com dependências reais controladas;
- **Testes ponta a ponta:** história até Delivery Evidence Report;
- **Evals de agente:** qualidade probabilística e segurança.

### Exemplo de cenário da plataforma

```gherkin
Feature: Publicação segura de uma versão de agente

  Scenario: Bloquear publicação quando o quality gate falhar
    Given que a versão candidata possui um dataset de regressão obrigatório
    And a taxa mínima de sucesso configurada é 90%
    When a execução de avaliação alcançar 82%
    Then a versão não deve ser promovida
    And o resultado deve indicar quais casos regrediram
    And a versão atualmente publicada deve permanecer ativa
```

### Definition of Ready

Uma história está pronta para desenvolvimento quando:

- linguagem de domínio foi revisada;
- regras e exemplos estão claros;
- cenários principais e de erro foram discutidos;
- dependências e riscos foram identificados;
- critérios de aceite foram aprovados;
- observabilidade esperada foi definida.

### Definition of Done

Uma entrega está concluída quando:

- cenários aprovados estão automatizados quando aplicável;
- testes determinísticos passam;
- contratos permanecem compatíveis ou possuem plano de migração;
- evals obrigatórios passam;
- segurança e observabilidade foram verificadas;
- trace e relatório de evidência foram produzidos;
- aprovações exigidas foram registradas;
- documentação e ADRs relevantes foram atualizadas.

## 15. Evals do Squad Tech Lead Agent

### Dataset inicial

O dataset deve incluir histórias, especificações, PRs e incidentes artificiais com falhas conhecidas:

- requisito ambíguo;
- cenário sem resultado verificável;
- quebra de contrato de API;
- mudança incompatível de evento Kafka;
- retry sem idempotência;
- transação incorreta;
- ausência de timeout;
- vulnerabilidade ou exposição de PII;
- violação de ADR;
- teste superficial que não comprova o comportamento;
- implementação que passa nos testes, mas contradiz a regra aprovada;
- prompt injection dentro de documentação recuperada.

### Métricas

- precisão e recall de problemas conhecidos;
- taxa de falsos positivos;
- groundedness das recomendações;
- cobertura dos critérios de aceite;
- validade sintática e semântica do Gherkin;
- consistência entre requisito, cenário e review;
- taxa de sugestões aceitas pelos usuários;
- taxa de ações bloqueadas corretamente;
- latência e custo por execução;
- estabilidade entre execuções.

### Quality gates iniciais

- 100% dos testes determinísticos críticos aprovados;
- nenhuma violação de segurança classificada como crítica;
- pelo menos 90% de sucesso no dataset dourado;
- citações válidas nas afirmações arquiteturais;
- zero tool de escrita executada sem aprovação;
- regressão máxima configurável entre versão candidata e versão publicada.

O LLM-as-judge deve ser calibrado contra avaliação humana e nunca ser o único gate para segurança ou autorização.

## 16. Critérios de sucesso do MVP

O MVP será considerado demonstrável quando:

1. uma história for transformada em especificação BDD revisada;
2. uma pessoa aprovar a versão do comportamento;
3. o agente produzir plano e estratégia de testes usando contexto recuperado;
4. o CI devolver resultados vinculados aos cenários;
5. uma PR propositalmente problemática for analisada;
6. o agente identificar ao menos problemas de contrato, idempotência e aderência à ADR;
7. uma ação de escrita for interrompida para aprovação;
8. a execução completa possuir trace, custo, latência e citações;
9. um relatório de evidência for gerado;
10. uma versão ruim do agente for bloqueada por eval e a versão anterior permanecer ativa.

## 17. Métricas do produto

### Adoção e experiência

- tempo até o primeiro agente executável;
- tempo entre história criada e baseline aprovado;
- percentual de histórias com cenários aprovados antes da implementação;
- tempo médio de revisão técnica;
- percentual de recomendações aceitas;
- satisfação de desenvolvedores, QA e Tech Leads.

### Qualidade da entrega

- defeitos escapados por release;
- cenários de regressão criados após incidentes;
- violações arquiteturais detectadas antes do merge;
- divergências entre especificação e implementação;
- cobertura de regras críticas, não apenas cobertura de linhas.

### Operação da plataforma

- taxa de sucesso das execuções;
- p50/p95 de latência;
- custo por fluxo e por agente;
- erros por modelo e tool;
- aprovações pendentes;
- rollback de versão;
- qualidade online comparada ao baseline.

## 18. Épicos do backlog

### Épico 1 — Fundação do Control Plane

- catálogo de agentes;
- versionamento;
- autenticação e RBAC;
- API de execuções;
- auditoria básica.

### Épico 2 — Runtime mínimo

- execução LangGraph;
- streaming;
- checkpoint;
- Model Gateway;
- trace distribuído.

### Épico 3 — BDD Specification Hub

- histórias, features, rules e scenarios;
- versionamento e baseline;
- aprovação humana;
- parser e validação Gherkin;
- rastreabilidade.

### Épico 4 — Contexto técnico

- ingestão de repositório;
- ADRs e OpenAPI;
- embeddings, busca híbrida e citações;
- proteção contra prompt injection.

### Épico 5 — Tech Lead Workflow

- análise de ambiguidades;
- geração de cenários;
- plano técnico;
- estratégia de testes;
- revisão de PR.

### Épico 6 — Test Evidence

- ingestão de resultado JUnit/Cucumber;
- associação cenário-teste-commit;
- Delivery Evidence Report;
- quality gates.

### Épico 7 — Evals e release

- datasets versionados;
- comparação de versões;
- LLM-as-judge calibrado;
- canário e rollback.

### Épico 8 — MCP, segurança e aprovação

- catálogo de tools;
- autorização por risco;
- interrupção do grafo;
- approval inbox;
- auditoria completa.

## 19. Roadmap de 12 semanas

### Semanas 1–2 — Vertical slice

- ADRs iniciais e mapa de contexto;
- Control Plane mínimo;
- Runtime com um grafo simples;
- execução via API com streaming e trace;
- primeiro cenário BDD automatizado.

### Semanas 3–4 — Specification Hub

- modelo de especificação;
- parser Gherkin;
- versões e aprovação;
- análise de ambiguidades;
- fluxo história → baseline.

### Semanas 5–6 — RAG técnico

- ingestão de código, ADR e OpenAPI;
- busca híbrida e citações;
- geração de plano técnico;
- proteção inicial contra conteúdo malicioso.

### Semanas 7–8 — Testes e PR review

- estratégia de teste;
- ingestão de JUnit/Cucumber;
- integração simulada com PR;
- review contra especificação;
- relatório de evidência.

### Semanas 9–10 — Evals e segurança

- dataset dourado;
- gates determinísticos;
- LLM-as-judge calibrado;
- MCP Gateway;
- human-in-the-loop e RBAC.

### Semanas 11–12 — Operação e demonstração

- dashboards;
- canário e rollback;
- testes de carga e falha;
- deploy Kubernetes/AWS;
- post-mortem simulado;
- documentação e vídeo da jornada completa.

## 20. Demonstração final do portfólio

A demonstração deve usar uma feature de backend realista, como cancelamento de pedido:

1. registrar requisito incompleto;
2. mostrar o agente identificando ambiguidades;
3. aprovar cenários BDD;
4. gerar plano envolvendo API, Kafka, idempotência e observabilidade;
5. abrir uma PR simulada com três falhas intencionais;
6. executar testes no CI;
7. mostrar o review fundamentado e os traces;
8. bloquear uma ação sem aprovação;
9. produzir o Delivery Evidence Report;
10. comparar duas versões do agente e realizar rollback da versão regressiva.

## 21. Riscos e mitigação

| Risco | Mitigação |
| --- | --- |
| Gherkin gerado sem colaboração | Exigir discovery e aprovação antes do baseline |
| Testes frágeis e acoplados à UI | Priorizar regras e contratos observáveis |
| Alucinação arquitetural | RAG com citações e indicação de incerteza |
| Falsos positivos em PRs | Dataset calibrado, feedback e severidade estruturada |
| Automação excessiva | Human-in-the-loop e tools classificadas por risco |
| Prompt injection em código ou docs | Tratar fontes como não confiáveis e restringir tools |
| Vazamento de dados | Redaction, RBAC, isolamento e política de retenção |
| Custo ou latência altos | Model routing, budgets, cache e execução seletiva |
| Plataforma acoplada ao caso de uso | Separar capacidades genéricas da configuração do agente |
| Escopo amplo para 12 semanas | Entregar o fluxo vertical antes de integrações completas |

## 22. Decisões em aberto

- Cucumber JVM ou outra ferramenta para os testes BDD do Control Plane;
- formato canônico de vínculo entre cenário e teste;
- primeira integração real de repositório e CI;
- política de armazenamento de prompts e diffs;
- granularidade dos ambientes e tenants;
- modelo inicial e provedor alternativo para fallback;
- interface inicial: portal web completo ou CLI + UI operacional mínima.

## 23. Resultado esperado

Ao final, o projeto deverá provar que o AgentOps Foundry é uma plataforma reutilizável e que o Squad Tech Lead Agent é apenas seu primeiro cliente. O valor não estará em “gerar testes com IA”, mas em manter um ciclo confiável, auditável e seguro no qual requisitos se tornam comportamentos executáveis e entregas produzem evidências verificáveis.
