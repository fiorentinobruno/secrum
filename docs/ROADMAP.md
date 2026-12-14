# Roadmap de férias: backend + IA

**Período:** 14/12/2026 a 07/03/2027 (12 semanas)

**Meta:** 15h por semana (2h por dia útil e 5h no fim de semana, com um dia do fim de semana livre). **Mínimo:** 10h. Cumprir o mínimo conta como semana cumprida.

**Sucesso em março:** escrever sem IA um serviço FastAPI com autenticação, PostgreSQL, testes e Docker, e explicar cada etapa de um pipeline de RAG.

## Fases

| Fase | Quando | O que aprender | Pronto quando você, sem IA |
|---|---|---|---|
| 1. Base | 14/12 a 03/01 | Python (tipos e async), HTTP e REST, FastAPI do zero, SQL (joins, índices, `EXPLAIN`, transações e isolamento), SQLAlchemy | escreve um CRUD com duas tabelas relacionadas |
| 2. Serviço completo | 04/01 a 17/01 | Autenticação, pytest, Docker e Compose, logs, erros, concorrência (processos, threads, event loop), prévia de API de LLM | sobe o serviço com Docker, com login e testes |
| 3. Microsserviços | 18/01 a 31/01 | Redis, filas e workers, repetição e idempotência, comunicação entre serviços, falhas (timeouts, serviço fora do ar, mensagem duplicada), banco não relacional | tira uma tarefa lenta da API e a processa num worker |
| 4. IA no backend | 01/02 a 21/02 | Chamada de ferramentas, embeddings, busca vetorial, RAG, avaliação das respostas, MCP | explica e monta cada etapa de um RAG |
| 5. Node e TypeScript | 22/02 a 07/03 | TypeScript, assincronismo, uma API em Node revendo os conceitos anteriores | refaz em Node um serviço pequeno que fez em Python |

## Como estudar

- Nos projetos de aprendizado, você escreve o código. O Claude explica, propõe exercícios e revisa.
- Projetos de entrega (um dashboard, por exemplo), em que o Claude pode codar quase tudo, não contam nas horas.

## Projetos

- Tema: agente de faculdade, descrito em [PROJETO.md](PROJETO.md).
- Um único backend que cresce da fase 1 à 4 (CRUD, login e Docker, worker, IA). Na fase 5 entra o bot no celular, em Node.

## Ajustes

- A fase 1 pega Natal e Ano Novo.
- Se algo atrasar, encurte a fase 5 em vez de pular a base. Se as tarefas no estágio forem em Node, Node sobe para a fase 2 e deixa de ser a folga.

## Depois das férias

Algoritmos para entrevistas, nuvem e system design a fundo.
