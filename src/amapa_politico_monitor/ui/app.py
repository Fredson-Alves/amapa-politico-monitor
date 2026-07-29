"""Interface Streamlit do projeto Amapá Político Monitor."""

from __future__ import annotations

import streamlit as st

from amapa_politico_monitor.models.news_item import NewsItem
from amapa_politico_monitor.services.news_collection_service import (
    NewsCollectionService,
)
from amapa_politico_monitor.ui.mock_data import get_mock_news


st.set_page_config(
    page_title="Amapá Político Monitor",
    page_icon="📰",
    layout="wide",
)


def build_sidebar() -> dict[str, object]:
    """Constrói o formulário de filtros e execução do monitoramento."""
    st.sidebar.header("Filtro de Monitoramento")

    termo = st.sidebar.text_input(
        "Termo de pesquisa",
        value="política",
    )

    periodo = st.sidebar.selectbox(
        "Período",
        [
            "Últimos 7 dias",
            "Últimos 30 dias",
            "Últimos 90 dias",
        ],
    )

    municipio = st.sidebar.selectbox(
        "Município",
        [
            "Todos",
            "Macapá",
            "Santana",
            "Oiapoque",
        ],
    )

    categoria = st.sidebar.selectbox(
        "Categoria",
        [
            "Todas",
            "Governo",
            "Ministério Público",
            "Legislativo",
            "Eleitoral",
        ],
    )

    executar = st.sidebar.button(
        "Executar Monitoramento",
        type="primary",
        use_container_width=True,
    )

    restaurar_mock = st.sidebar.button(
        "Restaurar dados simulados",
        use_container_width=True,
    )

    return {
        "termo": termo,
        "periodo": periodo,
        "municipio": municipio,
        "categoria": categoria,
        "executar": executar,
        "restaurar_mock": restaurar_mock,
    }


def filter_news(
    news_items: list[NewsItem],
    filters: dict[str, object],
) -> list[NewsItem]:
    """Filtra notícias com base nos valores selecionados na interface."""
    filtered = list(news_items)

    termo = str(filters.get("termo", "")).strip().lower()
    municipio = str(filters.get("municipio", "Todos"))
    categoria = str(filters.get("categoria", "Todas"))

    if termo:
        filtered = [
            item
            for item in filtered
            if termo in item.titulo.lower()
            or termo in item.resumo.lower()
        ]

    if municipio != "Todos":
        filtered = [
            item
            for item in filtered
            if municipio in item.municipios
        ]

    if categoria != "Todas":
        filtered = [
            item
            for item in filtered
            if item.categoria == categoria
        ]

    return filtered


def render_metrics(news_items: list[NewsItem]) -> None:
    """Exibe cards com estatísticas das notícias apresentadas."""
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Notícias exibidas",
        len(news_items),
    )

    col2.metric(
        "Municípios",
        len(
            {
                municipio
                for item in news_items
                for municipio in item.municipios
            }
        ),
    )

    col3.metric(
        "Órgãos",
        len(
            {
                orgao
                for item in news_items
                for orgao in item.orgaos
            }
        ),
    )

    col4.metric(
        "Categorias",
        len(
            {
                item.categoria
                for item in news_items
                if item.categoria
            }
        ),
    )


def render_results(news_items: list[NewsItem]) -> None:
    """Exibe tabela, seleção e detalhes das notícias."""
    st.subheader("Resultados do monitoramento")

    if not news_items:
        st.info(
            "Nenhuma notícia corresponde aos filtros selecionados."
        )
        return

    table_data = [
        {
            "Título": item.titulo,
            "Fonte": item.fonte,
            "Município": ", ".join(item.municipios) or "—",
            "Categoria": item.categoria or "—",
            "Impacto": item.impacto_institucional or "—",
        }
        for item in news_items
    ]

    st.dataframe(
        table_data,
        use_container_width=True,
        hide_index=True,
    )

    st.subheader("Detalhes da notícia")

    selected = st.selectbox(
        "Selecione uma notícia",
        options=[item.id for item in news_items],
        format_func=lambda value: next(
            item.titulo
            for item in news_items
            if item.id == value
        ),
    )

    selected_item = next(
        item
        for item in news_items
        if item.id == selected
    )

    st.markdown(f"### {selected_item.titulo}")
    st.write(selected_item.resumo)
    st.write(f"**Fonte:** {selected_item.fonte}")

    if selected_item.url:
        st.link_button(
            "Abrir notícia na fonte",
            selected_item.url,
        )
    else:
        st.write("**URL:** —")

    st.write(
        f"**Municípios:** "
        f"{', '.join(selected_item.municipios) or '—'}"
    )
    st.write(
        f"**Órgãos:** "
        f"{', '.join(selected_item.orgaos) or '—'}"
    )
    st.write(
        f"**Palavras-chave:** "
        f"{', '.join(selected_item.palavras_chave) or '—'}"
    )


def render_report(news_items: list[NewsItem]) -> None:
    """Exibe um relatório sintético em Markdown."""
    st.subheader("Relatório de monitoramento")

    municipalities = {
        municipio
        for item in news_items
        for municipio in item.municipios
    }

    organizations = {
        orgao
        for item in news_items
        for orgao in item.orgaos
    }

    report = "# Relatório de Monitoramento\n\n"
    report += f"- Notícias exibidas: {len(news_items)}\n"
    report += (
        f"- Municípios identificados: "
        f"{len(municipalities)}\n"
    )
    report += (
        f"- Órgãos identificados: "
        f"{len(organizations)}\n\n"
    )
    report += "## Destaques\n"

    if news_items:
        for item in news_items[:3]:
            report += f"- {item.titulo}\n"
    else:
        report += "- Nenhum destaque disponível.\n"

    st.markdown(report)


def initialize_session_state() -> None:
    """Inicializa a fonte de dados da sessão."""
    if "news_items" not in st.session_state:
        st.session_state.news_items = get_mock_news()

    if "data_source" not in st.session_state:
        st.session_state.data_source = "mock"


def execute_real_search(query: str) -> None:
    """Executa a busca real e atualiza os dados da sessão."""
    normalized_query = query.strip()

    if not normalized_query:
        st.warning("Informe um termo de pesquisa.")
        return

    try:
        with st.spinner(
            "Buscando notícias públicas na internet..."
        ):
            service = NewsCollectionService()
            collected_news = service.search(normalized_query)

        if collected_news:
            st.session_state.news_items = collected_news
            st.session_state.data_source = "serper"

            st.success(
                "Busca concluída: "
                f"{len(collected_news)} resultados encontrados."
            )
        else:
            st.warning(
                "A busca foi concluída, mas nenhum resultado foi "
                "encontrado. Os dados anteriores foram mantidos."
            )

    except Exception as exc:
        st.error(
            "Não foi possível concluir a busca real. "
            "Os dados anteriores foram mantidos."
        )
        st.caption(f"Detalhe técnico: {exc}")


def restore_mock_data() -> None:
    """Restaura os dados simulados da demonstração."""
    st.session_state.news_items = get_mock_news()
    st.session_state.data_source = "mock"
    st.success("Dados simulados restaurados.")


def main() -> None:
    """Renderiza a interface principal."""
    initialize_session_state()

    st.title("Amapá Político Monitor")
    st.write(
        "Monitoramento de notícias políticas públicas "
        "do Estado do Amapá."
    )

    filters = build_sidebar()

    if bool(filters["restaurar_mock"]):
        restore_mock_data()

    if bool(filters["executar"]):
        execute_real_search(str(filters["termo"]))

    all_news = st.session_state.news_items

    # A consulta textual já foi aplicada pela Serper. Reaplicar o mesmo
    # termo localmente pode ocultar resultados relevantes cujo título ou
    # resumo não repitam literalmente a expressão pesquisada.
    display_filters = dict(filters)
    if st.session_state.data_source == "serper":
        display_filters["termo"] = ""

    visible_news = filter_news(all_news, display_filters)

    if st.session_state.data_source == "serper":
        st.caption("Fonte atual: busca real via Serper.")
    else:
        st.caption(
            "Fonte atual: dados simulados de demonstração."
        )

    render_metrics(visible_news)

    tab1, tab2 = st.tabs(
        [
            "Resultados",
            "Sobre o Projeto",
        ]
    )

    with tab1:
        render_results(visible_news)
        render_report(visible_news)

    with tab2:
        st.markdown(
            """
            ## Sobre o Projeto

            O Amapá Político Monitor é uma aplicação para coleta,
            estruturação e análise de notícias políticas públicas
            relacionadas ao Estado do Amapá.

            A aplicação pode operar com dados simulados e também
            executar buscas reais por meio da Serper.

            A integração com modelos de inteligência artificial
            será realizada em etapa posterior.
            """
        )


if __name__ == "__main__":
    main()
