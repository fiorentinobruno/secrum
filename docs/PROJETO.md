# Projeto: agente de faculdade

Um agente, feito primeiro para mim, que guarda o semestre inteiro e o mantém atualizado. O nome ainda não foi escolhido.

## Dores que resolve

- Perder atividades em semestre corrido.
- Estudar para prova em cima da hora.
- Gastar tempo procurando material.
- Baixar e reenviar os mesmos arquivos para várias IAs.
- Anotações espalhadas entre bloco de notas, Notion e WhatsApp.

## Primeira versão

1. Importar o plano da disciplina em PDF, com confirmação das datas extraídas.
2. Ver, por matéria, prazos, provas e atividades.
3. Guardar cada material e anotação uma vez só, na matéria correspondente.
4. Pelo chat, criar, alterar e apagar itens e perguntar sobre o material, com a fonte citada.

## Decisões de desenho

- Registrar uma atividade avisada no meio do semestre precisa ser rápido (ex.: "lista 3 de cálculo para sexta").
- Um servidor MCP expõe o material, para o Claude e outras IAs compatíveis consultarem sem novo envio.
- O valor não está no calendário, que o Google Calendar já resolve, e sim no agente preenchendo e mantendo tudo.

## Encaixe no roadmap

| Fase | O que entra |
|---|---|
| 1 e 2 | Matérias, atividades e prazos, com login; a IA lê o plano em PDF e eu confirmo as datas |
| 3 | Upload de material e worker que processa arquivos e dispara lembretes |
| 4 | Chat que altera itens e responde sobre cada matéria citando a fonte; MCP |
| 5 | Bot no celular, em Node |

## Fica para depois

Importação automática de Notion, WhatsApp e Moodle, voz, rotinas proativas, tutor, outros usuários e planos pagos.

## Arquitetura sugerida

Monólito modular: um repositório e uma API organizada por assunto. Sem microsserviços por enquanto.

```
app/
  materias/     router, service, repository, models, schemas
  atividades/   (mesma divisão)
  materiais/    upload e busca            (fase 3)
  agente/       chat e ferramentas        (fase 4)
  core/         config, banco, autenticação
worker/         processa arquivos e lembretes   (fase 3)
mcp/            expõe o material para outras IAs (fase 4)
bot/            Node, serviço separado     (fase 5)
```

- Rota chama service, service chama repository.
- O agente e o MCP usam os mesmos services da API, nunca o banco direto.
- Toda tabela principal nasce ligada a um usuário.
- PostgreSQL (com pgvector na fase 4), Redis para a fila, arquivos em pasta local no começo.
- Começar com um `main.py` só e separar em camadas quando ele começar a incomodar.

## Dia 1 (previsto para 15/12/2026, 2h)

1. No papel, desenhar matéria e atividade: campos, tipos e relação (30 min).
2. `uv init` e `uv add "fastapi[standard]"` (15 min).
3. Escrever à mão `GET /health`, `POST /materias` e `GET /materias`, com lista em memória (60 min).
4. Testar em `/docs` (`uv run fastapi dev main.py`), commit e anotar onde travou (15 min).

Tentar sozinho por 15 minutos antes de perguntar, e pedir explicação ou pista, não o código.

## Marco

Usar desde o primeiro dia de aula, em março de 2027. Até lá, testar com o material do semestre passado.
