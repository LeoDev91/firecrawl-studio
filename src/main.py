import uvicorn
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from src.app.core.config import settings
from src.app.api.endpoints import router as api_router

app = FastAPI(
    title=settings.APP_NAME,
    description="Aplicação para conversão de arquivos locais utilizando a API Firecrawl Parse",
    version="1.0.0"
)

templates = Jinja2Templates(directory="src/app/templates")

app.include_router(api_router)

@app.get("/", response_class=HTMLResponse)
async def serve_ui(request: Request):
    """
    Rota principal para renderizar a interface web da aplicação.
    """
    return templates.TemplateResponse("index.html", {"request": request})

if __name__ == "__main__":
    uvicorn.run(
        "src.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=(settings.APP_ENV == "development")
    )
