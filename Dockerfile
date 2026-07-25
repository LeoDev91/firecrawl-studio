FROM python:3.11-slim

# Evita criação de arquivos .pyc e força stdout sem buffer
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

WORKDIR /app

# Instalar dependências de sistema para o Python
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copiar e instalar dependências Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código fonte da aplicação
COPY . .

# Expor a porta configurada
EXPOSE 8000

# Executar a aplicação usando Uvicorn lendo do ponto de entrada src.main:app
CMD ["python", "-m", "src.main"]
