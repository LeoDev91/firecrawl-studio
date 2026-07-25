import requests
from typing import Dict, Any, Optional
from src.app.core.config import settings

class FirecrawlService:
    BASE_URL = "https://api.firecrawl.dev/v2"

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or settings.FIRECRAWL_API_KEY

    def _get_headers(self) -> Dict[str, str]:
        if not self.api_key:
            raise ValueError("A chave de API FIRECRAWL_API_KEY não foi configurada no arquivo .env.")
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

    def parse_document(self, file_bytes: bytes, filename: str, mime_type: str) -> Dict[str, Any]:
        """POST /v2/parse - Converte documentos locais (PDF, DOCX, XLSX, HTML, etc.)"""
        if not self.api_key:
            raise ValueError("A chave de API FIRECRAWL_API_KEY não foi configurada no arquivo .env.")

        url = f"{self.BASE_URL}/parse"
        headers = {"Authorization": f"Bearer {self.api_key}"}
        files = {"file": (filename, file_bytes, mime_type)}

        response = requests.post(url, headers=headers, files=files, timeout=60)
        if response.status_code != 200:
            raise RuntimeError(f"Erro no Firecrawl Parse ({response.status_code}): {response.text}")
        return response.json()

    def scrape_url(self, page_url: str, formats: Optional[list] = None) -> Dict[str, Any]:
        """POST /v2/scrape - Extrai o conteúdo de uma URL pública em Markdown/HTML/Links"""
        url = f"{self.BASE_URL}/scrape"
        payload = {
            "url": page_url,
            "formats": formats or ["markdown"]
        }
        response = requests.post(url, headers=self._get_headers(), json=payload, timeout=60)
        if response.status_code != 200:
            raise RuntimeError(f"Erro no Firecrawl Scrape ({response.status_code}): {response.text}")
        return response.json()

    def search_web(self, query: str, limit: int = 5) -> Dict[str, Any]:
        """POST /v2/search - Pesquisa na web por termo e retorna páginas convertidas"""
        url = f"{self.BASE_URL}/search"
        payload = {
            "query": query,
            "limit": limit
        }
        response = requests.post(url, headers=self._get_headers(), json=payload, timeout=60)
        if response.status_code != 200:
            raise RuntimeError(f"Erro no Firecrawl Search ({response.status_code}): {response.text}")
        return response.json()

    def map_site(self, site_url: str) -> Dict[str, Any]:
        """POST /v2/map - Mapeia todas as URLs/links de um site ou domínio"""
        url = f"{self.BASE_URL}/map"
        payload = {"url": site_url}
        response = requests.post(url, headers=self._get_headers(), json=payload, timeout=60)
        if response.status_code != 200:
            raise RuntimeError(f"Erro no Firecrawl Map ({response.status_code}): {response.text}")
        return response.json()

    def crawl_site(self, site_url: str, limit: int = 10) -> Dict[str, Any]:
        """POST /v2/crawl - Faz a varredura e raspagem em lote de um site inteiro"""
        url = f"{self.BASE_URL}/crawl"
        payload = {
            "url": site_url,
            "limit": limit
        }
        response = requests.post(url, headers=self._get_headers(), json=payload, timeout=60)
        if response.status_code != 200:
            raise RuntimeError(f"Erro no Firecrawl Crawl ({response.status_code}): {response.text}")
        return response.json()

    def create_monitor(self, target_url: str, schedule: str = "every 1 hour", goal: str = "") -> Dict[str, Any]:
        """POST /v2/monitor - Cria um monitoramento recorrente em uma página web"""
        url = f"{self.BASE_URL}/monitor"
        payload = {
            "url": target_url,
            "schedule": schedule
        }
        if goal:
            payload["goal"] = goal

        response = requests.post(url, headers=self._get_headers(), json=payload, timeout=60)
        if response.status_code != 200:
            raise RuntimeError(f"Erro no Firecrawl Monitor ({response.status_code}): {response.text}")
        return response.json()

    def search_papers(self, query: str) -> Dict[str, Any]:
        """GET /v2/search/research/papers - Busca no índice acadêmico e GitHub"""
        url = f"{self.BASE_URL}/search/research/papers"
        params = {"query": query}
        headers = {}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"

        response = requests.get(url, headers=headers, params=params, timeout=60)
        if response.status_code != 200:
            raise RuntimeError(f"Erro no Firecrawl Research ({response.status_code}): {response.text}")
        return response.json()
