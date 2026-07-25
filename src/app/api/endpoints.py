from fastapi import APIRouter, UploadFile, File, HTTPException, status, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, HttpUrl
from typing import Optional, List
from src.app.services.firecrawl_service import FirecrawlService

router = APIRouter(prefix="/api/v1", tags=["Firecrawl Suite"])

# Schemas de Entrada (Pydantic)
class ScrapeRequest(BaseModel):
    url: str

class SearchRequest(BaseModel):
    query: str
    limit: Optional[int] = 5

class MapRequest(BaseModel):
    url: str

class CrawlRequest(BaseModel):
    url: str
    limit: Optional[int] = 10

class MonitorRequest(BaseModel):
    url: str
    schedule: Optional[str] = "every 1 hour"
    goal: Optional[str] = ""

# Endpoints API

@router.post("/convert")
async def convert_file(file: UploadFile = File(...)):
    """Conversão de arquivos locais (PDF, DOCX, XLSX, HTML, etc.) para Markdown"""
    if not file:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Nenhum arquivo foi enviado.")
    try:
        content = await file.read()
        service = FirecrawlService()
        result = service.parse_document(
            file_bytes=content,
            filename=file.filename or "documento",
            mime_type=file.content_type or "application/octet-stream"
        )
        return JSONResponse(status_code=status.HTTP_200_OK, content=result)
    except ValueError as ve:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Falha na conversão: {str(e)}")

@router.post("/scrape")
async def scrape_url(body: ScrapeRequest):
    """Raspagem e extração de Markdown de uma URL pública"""
    try:
        service = FirecrawlService()
        result = service.scrape_url(page_url=body.url)
        return JSONResponse(status_code=status.HTTP_200_OK, content=result)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@router.post("/search")
async def search_web(body: SearchRequest):
    """Pesquisa inteligente na Web com páginas convertidas"""
    try:
        service = FirecrawlService()
        result = service.search_web(query=body.query, limit=body.limit or 5)
        return JSONResponse(status_code=status.HTTP_200_OK, content=result)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@router.post("/map")
async def map_site(body: MapRequest):
    """Mapeia todos os links/URLs de um site"""
    try:
        service = FirecrawlService()
        result = service.map_site(site_url=body.url)
        return JSONResponse(status_code=status.HTTP_200_OK, content=result)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@router.post("/crawl")
async def crawl_site(body: CrawlRequest):
    """Varredura e raspagem completa de um site em lote"""
    try:
        service = FirecrawlService()
        result = service.crawl_site(site_url=body.url, limit=body.limit or 10)
        return JSONResponse(status_code=status.HTTP_200_OK, content=result)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@router.post("/monitor")
async def create_monitor(body: MonitorRequest):
    """Cria um monitoramento recorrente de alterações em página web"""
    try:
        service = FirecrawlService()
        result = service.create_monitor(target_url=body.url, schedule=body.schedule or "every 1 hour", goal=body.goal or "")
        return JSONResponse(status_code=status.HTTP_200_OK, content=result)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@router.get("/research")
async def research_papers(q: str = Query(..., description="Termo de busca acadêmica/código")):
    """Pesquisa no índice de papers científicos e repositórios GitHub"""
    try:
        service = FirecrawlService()
        result = service.search_papers(query=q)
        return JSONResponse(status_code=status.HTTP_200_OK, content=result)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
