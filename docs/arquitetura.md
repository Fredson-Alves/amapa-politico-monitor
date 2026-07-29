# Arquitetura

## Visão Geral

O Amapá Político Monitor está consolidado, nesta baseline, como uma aplicação acadêmica em Python com interface Streamlit e dados mockados.

A arquitetura preserva uma separação clara entre interface, aplicação, serviços, ferramentas e domínio. O desenho também mantém pontos de extensão para uma evolução futura com CrewAI, OpenAI, Serper ou outras fontes externas, mas nenhuma dessas integrações está ativa no fluxo mock atual.

## Camadas e Responsabilidades

### UI

Local: `src/amapa_politico_monitor/ui/`

Responsabilidades:

- renderizar a interface Streamlit;
- receber filtros do usuário;
- carregar dados mockados;
- exibir métricas, tabela, detalhes e relatório simulado;
- manter a demonstração local sem chamadas externas.

A UI não deve chamar OpenAI, Serper ou qualquer API externa diretamente. Quando o fluxo real for implementado, a UI deve conversar apenas com uma camada de aplicação ou serviço interno.

### Aplicação e Orquestração

Locais:

- `src/amapa_politico_monitor/main.py`
- `src/amapa_politico_monitor/crew.py`
- `src/amapa_politico_monitor/crews/`
- `src/amapa_politico_monitor/agents/`
- `src/amapa_politico_monitor/tasks/`

Responsabilidades:

- organizar pontos de entrada;
- preparar a futura orquestração com CrewAI;
- representar agentes e tarefas de monitoramento;
- manter o fluxo multiagente separado da interface.

Na baseline mock, essa estrutura existe como base arquitetural e não é usada pela interface para executar um fluxo real com APIs externas.

### Serviços

Local: `src/amapa_politico_monitor/services/`

Responsabilidades:

- encapsular regras operacionais testáveis;
- representar coleta simulada;
- enriquecer notícias com regras determinísticas locais;
- proteger o domínio de detalhes de integração.

Serviços são o local adequado para coordenar chamadas a adaptadores no futuro, sempre com testes e mocks.

### Ferramentas

Local: `src/amapa_politico_monitor/tools/`

Responsabilidades:

- concentrar adaptadores de busca e ferramentas auxiliares;
- servir como ponto de extensão para integrações futuras;
- evitar que detalhes externos vazem para a UI.

Qualquer integração futura com Serper, APIs públicas, scrapers ou mecanismos de busca deve entrar por esta fronteira, mediada por serviços ou orquestração.

### Domínio

Local: `src/amapa_politico_monitor/models/`

Responsabilidades:

- representar entidades centrais;
- padronizar atributos de notícia;
- manter dados independentes de Streamlit, CrewAI ou provedores externos.

O modelo principal atual é `NewsItem`.

### Configuração

Locais:

- `src/amapa_politico_monitor/settings.py`
- `src/amapa_politico_monitor/config/`
- `.env.example`

Responsabilidades:

- centralizar parâmetros;
- expor listas determinísticas locais;
- documentar variáveis esperadas sem versionar segredos.

O arquivo `.env` nunca deve ser versionado.

## Fluxo da Interface Mock

```text
Usuário
  ↓
Streamlit UI
  ↓
Filtros locais
  ↓
get_mock_news()
  ↓
Lista de NewsItem simulados
  ↓
filter_news()
  ↓
Métricas, tabela, detalhe e relatório Markdown simulado
```

Características do fluxo mock:

- dados carregados de `ui/mock_data.py`;
- filtros executados em memória;
- nenhuma chamada externa;
- nenhum uso real de OpenAI;
- nenhum uso real de Serper;
- nenhum acionamento real de CrewAI pela UI.

## Fluxo Futuro Real

```text
Usuário
  ↓
Streamlit UI
  ↓
Camada de aplicação
  ↓
Serviços de monitoramento
  ↓
Orquestração CrewAI
  ↓
Ferramentas/adaptadores externos
  ↓
Normalização para NewsItem
  ↓
Enriquecimento e classificação
  ↓
Persistência, relatório e retorno para UI
```

Regras para o fluxo futuro:

- a UI não chama provedores externos diretamente;
- credenciais ficam fora do código e fora do Git;
- chamadas reais devem ser isoladas em ferramentas/adaptadores;
- serviços devem permitir testes com mocks;
- falhas externas devem ser tratadas sem quebrar a interface;
- qualquer integração com OpenAI, Serper ou CrewAI real deve ser introduzida em etapa própria.

## Separação de Responsabilidades

```text
ui/          apresentação e interação local
services/    regras de aplicação e coordenação testável
tools/       adaptadores e pontos de integração
models/      estruturas de domínio
agents/      papéis especializados futuros
tasks/       tarefas futuras da orquestração
crews/       composição futura do fluxo CrewAI
config/      listas e configurações determinísticas
```

Essa separação permite manter a baseline mock estável enquanto o projeto evolui para integrações reais com menor acoplamento.

## Estado da Baseline

Estado validado:

- aplicação Streamlit funcional em modo mock;
- execução oficial por `streamlit run src/amapa_politico_monitor/ui/app.py`;
- endereço local padrão `http://127.0.0.1:8501/`;
- suíte com 29 testes aprovados;
- nenhuma chamada externa realizada;
- nenhum comportamento funcional alterado durante a consolidação documental.
