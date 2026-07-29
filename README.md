# Amapá Político Monitor

Baseline acadêmica estável para monitoramento demonstrativo de notícias políticas públicas do Estado do Amapá.

Versão documental consolidada: `v1.0.0-mock`

---

## Objetivo

O Amapá Político Monitor tem como objetivo demonstrar, em ambiente acadêmico, um fluxo organizado para acompanhamento de notícias políticas e institucionais do Amapá.

Nesta baseline, o projeto prioriza clareza arquitetural, execução local, interface demonstrativa e testes automatizados. A aplicação não realiza coleta real na internet, não chama OpenAI, não chama Serper e não executa integrações externas.

---

## Arquitetura Atual

A versão atual combina:

- Python como base da aplicação;
- Streamlit como interface local demonstrativa;
- CrewAI como referência arquitetural para futura orquestração multiagente;
- serviços Python para coleta simulada e enriquecimento determinístico;
- modelo de domínio `NewsItem` para representar notícias;
- dados mockados na camada de UI.

A estrutura principal está em [src/amapa_politico_monitor](src/amapa_politico_monitor).

Camadas principais:

- `ui/`: interface Streamlit e dados simulados;
- `models/`: entidades de domínio;
- `services/`: regras operacionais testáveis;
- `agents/`, `tasks/` e `crews/`: estrutura preparada para fluxos com CrewAI;
- `tools/`: ponto de extensão para futuras ferramentas;
- `config/`: listas e parâmetros determinísticos locais.

---

## Dados Mockados e Chamadas Externas

Esta baseline usa apenas dados mockados definidos em `src/amapa_politico_monitor/ui/mock_data.py`.

Não há chamadas reais para:

- OpenAI;
- Serper;
- APIs de notícias;
- mecanismos externos de busca;
- serviços externos de coleta.

As dependências podem existir no projeto para evolução futura, mas não são integradas ao fluxo mock validado nesta versão.

---

## Execução Oficial

Com o ambiente virtual ativado e as dependências instaladas, execute:

```bash
streamlit run src/amapa_politico_monitor/ui/app.py
```

Endereço local padrão:

```text
http://127.0.0.1:8501/
```

---

## Funcionalidades Disponíveis

- Interface Streamlit local;
- filtros por termo, período, município e categoria;
- métricas resumidas de notícias, municípios, órgãos e categorias;
- tabela de resultados simulados;
- detalhe individual de notícia;
- relatório simulado em Markdown;
- aba institucional "Sobre o Projeto";
- serviços de coleta simulada e enriquecimento determinístico cobertos por testes.

---

## Testes

Comando:

```bash
pytest -q
```

Resultado validado da baseline:

```text
29 passed
```

A suíte cobre estrutura do projeto, importações, modelo de domínio, configuração de municípios, serviços de coleta e enriquecimento, além da configuração esperada para deploy Streamlit.

---

## Segurança

Nunca versionar o arquivo `.env`.

Use `.env.example` apenas como referência de variáveis esperadas. Valores reais, tokens, chaves de API e segredos locais devem permanecer fora do controle de versão.

O `.gitignore` deve manter, no mínimo, padrões para `.env`, `.venv/`, cache Python, arquivos `.pyc`, `.pytest_cache/`, `logs/` e `output/`.

---

## Limitações Atuais

- a interface apresenta dados simulados;
- não há coleta real de notícias;
- não há persistência em banco de dados;
- não há histórico operacional;
- não há autenticação de usuários;
- não há integração ativa com OpenAI, Serper ou CrewAI real;
- o relatório exibido é demonstrativo;
- o escopo atual é acadêmico e não substitui análise institucional formal.

---

## Próximos Passos

- definir contrato para fluxo real de coleta;
- isolar adaptadores externos antes de ativar qualquer API;
- implementar configuração segura de credenciais;
- ampliar testes para integrações futuras com mocks;
- adicionar persistência e histórico quando o fluxo real for aprovado;
- evoluir relatórios para formatos exportáveis;
- documentar critérios de validação de fontes públicas.

---

## Documentação Complementar

- [docs/arquitetura.md](docs/arquitetura.md)
- [docs/prompts_codex.md](docs/prompts_codex.md)
- [docs/status_projeto.md](docs/status_projeto.md)
- [docs/release-academica-v1.md](docs/release-academica-v1.md)
- [docs/roadmap-v1.md](docs/roadmap-v1.md)

---

## Aviso

Este projeto destina-se exclusivamente ao monitoramento demonstrativo de informações públicas em contexto acadêmico. As informações apresentadas nesta baseline são simuladas e não substituem procedimentos formais de análise, verificação ou investigação.

## Autor

Fredson Alves

GitHub: https://github.com/FredsonAlves
