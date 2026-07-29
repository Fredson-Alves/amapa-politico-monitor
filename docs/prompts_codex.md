# Prompts Codex

## Prompt 02 — Auditoria arquitetural

Objetivo: revisar a estrutura do projeto, verificar separação de responsabilidades e confirmar se a baseline acadêmica poderia permanecer estável sem ativar integrações externas.

Resultado obtido:

- estrutura em camadas identificada em `src/amapa_politico_monitor/`;
- separação entre UI, serviços, ferramentas, domínio, agentes, tasks e crews considerada adequada para a fase atual;
- interface Streamlit reconhecida como fluxo mock isolado;
- necessidade registrada de impedir chamadas diretas da UI para OpenAI, Serper ou APIs externas;
- recomendação de manter integrações reais para etapa futura, com adaptadores e testes próprios.

## Prompt 03 — Smoke test e execução local

Objetivo: validar a execução local da interface Streamlit em modo mock e confirmar o estado da suíte automatizada.

Comando oficial validado:

```bash
streamlit run src/amapa_politico_monitor/ui/app.py
```

Endereço local padrão:

```text
http://127.0.0.1:8501/
```

Resultado obtido:

- aplicação Streamlit funcionando em modo mock;
- interface acessível localmente;
- dados simulados carregados sem chamadas externas;
- nenhuma chamada real à OpenAI;
- nenhuma chamada real ao Serper;
- nenhum arquivo precisou ser alterado durante o smoke test;
- suíte automatizada validada com 29 testes aprovados e nenhuma falha.

## Consolidação da Baseline Mock

Objetivo: registrar documentalmente a baseline acadêmica estável sem alterar comportamento funcional.

Resultado esperado da etapa:

- README atualizado para refletir o estado mock;
- arquitetura documentada com fluxo atual e fluxo futuro;
- status do projeto registrado;
- `.gitignore` conferido para proteger `.env`, ambiente virtual, caches, logs e saídas geradas;
- testes executados novamente após alterações documentais.
