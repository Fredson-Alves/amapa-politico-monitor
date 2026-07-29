# Status do Projeto

## Status Atual

Baseline acadêmica estável em modo mock.

A aplicação Streamlit está funcional localmente com dados simulados. A versão atual não integra OpenAI, Serper, CrewAI real ou qualquer API externa no fluxo da interface.

## Funcionalidades Verificadas

- execução da interface Streamlit;
- acesso local em `http://127.0.0.1:8501/`;
- filtros por termo, período, município e categoria;
- exibição de métricas;
- tabela de resultados simulados;
- detalhe de notícia selecionada;
- relatório simulado em Markdown;
- aba "Sobre o Projeto";
- serviços de coleta simulada e enriquecimento determinístico;
- estrutura de projeto compatível com a baseline acadêmica.

## Testes Executados

Comando:

```bash
pytest -q
```

Resultado validado:

```text
29 passed
```

Cobertura funcional observada:

- estrutura do projeto;
- caminhos básicos;
- modelo `NewsItem`;
- configuração de municípios;
- serviço de coleta;
- serviço de enriquecimento;
- configuração esperada para Streamlit.

## Warnings Não Bloqueantes

- `.pytest_cache/` pode apresentar aviso de permissão em algumas operações de inspeção do repositório no ambiente local.
- `crewai_tools` emite `DeprecationWarning` relacionado a `crewai.utilities.lock_store`, sem falha na suíte.
- Dependências de integração futura podem existir no projeto mesmo sem uso real pela interface mock.
- O arquivo `.env` local existe apenas para uso privado e não deve ser lido, copiado ou versionado.

## Riscos Conhecidos

- ativar integrações externas diretamente na UI aumentaria acoplamento e risco de vazamento de credenciais;
- chamadas reais à OpenAI, Serper ou outras APIs exigem camada de adaptação, tratamento de erro e testes com mocks;
- dados mockados não representam cobertura real de notícias públicas;
- ausência de persistência impede histórico e auditoria operacional;
- relatório atual é demonstrativo e não deve ser usado como relatório institucional final.

## Backlog Técnico

- definir contrato de serviços para coleta real;
- criar adaptadores externos isolados para provedores aprovados;
- adicionar testes de integração com mocks;
- implementar persistência e histórico;
- criar camada de aplicação entre UI e serviços;
- formalizar tratamento de erros externos;
- ampliar validação de fontes;
- preparar exportações em JSON, Markdown e PDF;
- revisar uso futuro de CrewAI antes de ativar execução real.
