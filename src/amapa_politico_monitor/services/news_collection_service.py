"""Serviço responsável pela coleta de notícias públicas."""

from __future__ import annotations

from typing import Any, Callable
from urllib.parse import urlparse

from amapa_politico_monitor.logger import app_logger
from amapa_politico_monitor.models.news_item import NewsItem
from amapa_politico_monitor.tools.custom_tool import pesquisar_noticias_amapa


class NewsCollectionService:
    """Coleta e converte resultados de busca em objetos NewsItem."""

    def __init__(
        self,
        search_runner: Callable[[str], Any] | None = None,
    ) -> None:
        self._search_runner = search_runner or self._run_serper_search

    @staticmethod
    def _run_serper_search(query: str) -> Any:
        """Executa a ferramenta CrewAI usando o contrato atual."""
        return pesquisar_noticias_amapa.run(assunto=query)

    @staticmethod
    def _extract_source(url: str) -> str:
        """Extrai um nome simples de fonte a partir da URL."""
        if not url:
            return "Fonte não identificada"

        hostname = urlparse(url).netloc.lower()
        return hostname.removeprefix("www.") or "Fonte não identificada"

    @staticmethod
    def _detect_municipalities(text: str) -> list[str]:
        """Identifica municípios básicos mencionados no resultado."""
        municipalities = ["Macapá", "Santana", "Oiapoque"]
        normalized = text.lower()

        return [
            municipality
            for municipality in municipalities
            if municipality.lower() in normalized
        ]

    @staticmethod
    def _detect_category(text: str) -> str | None:
        """Classifica o resultado por regras simples, sem uso de IA."""
        normalized = text.lower()

        if "ministério público" in normalized or "mpap" in normalized:
            return "Ministério Público"

        if (
            "assembleia legislativa" in normalized
            or "deputado" in normalized
            or "legislativo" in normalized
        ):
            return "Legislativo"

        if (
            "eleição" in normalized
            or "eleitoral" in normalized
            or "candidato" in normalized
        ):
            return "Eleitoral"

        if (
            "governo" in normalized
            or "governador" in normalized
            or "secretaria" in normalized
        ):
            return "Governo"

        return None

    def search(self, query: str) -> list[NewsItem]:
        """Executa uma busca e converte cada resultado orgânico em notícia."""
        normalized_query = str(query).strip()

        if not normalized_query:
            raise ValueError("A consulta de busca não pode ser vazia.")

        try:
            app_logger.info(
                "Iniciando coleta de notícias para consulta: %s",
                normalized_query,
            )

            result = self._search_runner(normalized_query)

            if isinstance(result, str):
                # Mantém compatibilidade com o contrato legado,
                # com os testes existentes e com o fallback textual.
                return [
                    NewsItem(
                        id="coleta-simulada",
                        titulo="Coleta simulada",
                        resumo=result,
                        fonte="serviço",
                        url="",
                        data_publicacao=None,
                        municipios=[],
                        orgaos=[],
                        pessoas=[],
                        palavras_chave=[],
                        categoria=None,
                        impacto_institucional=None,
                    )
                ]

            if not isinstance(result, dict):
                raise TypeError(
                    "A ferramenta de busca retornou um formato não suportado."
                )

            organic_results = result.get("organic", [])

            if not isinstance(organic_results, list):
                raise TypeError(
                    "O campo 'organic' retornado pela busca é inválido."
                )

            news_items: list[NewsItem] = []

            for index, item in enumerate(organic_results, start=1):
                if not isinstance(item, dict):
                    continue

                title = str(item.get("title", "")).strip()
                url = str(item.get("link", "")).strip()
                snippet = str(item.get("snippet", "")).strip()

                if not title:
                    continue

                searchable_text = f"{title} {snippet}"

                news_items.append(
                    NewsItem(
                        id=f"serper-{index}",
                        titulo=title,
                        resumo=snippet or "Resumo não disponibilizado pela fonte.",
                        fonte=self._extract_source(url),
                        url=url,
                        data_publicacao=None,
                        municipios=self._detect_municipalities(searchable_text),
                        orgaos=[],
                        pessoas=[],
                        palavras_chave=[normalized_query],
                        categoria=self._detect_category(searchable_text),
                        impacto_institucional=None,
                    )
                )

            app_logger.info(
                "Coleta concluída com %s resultados estruturados.",
                len(news_items),
            )

            return news_items

        except Exception as exc:
            app_logger.exception("Falha na coleta de notícias: %s", exc)
            raise RuntimeError(
                "Falha ao executar a coleta de notícias."
            ) from exc