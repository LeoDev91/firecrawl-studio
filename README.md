# 🔥 Firecrawl Studio - Plataforma Web de Conversão & Extração Web

Aplicação web completa e intuitiva baseada na suíte **Firecrawl v2**, oferecendo uma interface centralizada e amigável para conversão de arquivos, raspagem de sites, pesquisa inteligente, mapeamento e monitoramento web.

---

## 🚀 Funcionalidades Disponíveis (Abas do App)

1. **📄 Conversão de Arquivos (`/v2/parse`)**: Converta arquivos locais (PDF, DOCX, XLSX, HTML, RTF, etc.) em Markdown limpo.
2. **🌐 Extração de URLs (`/v2/scrape`)**: Raspe o conteúdo de qualquer página pública na web e converta para Markdown.
3. **🔍 Pesquisa na Web (`/v2/search`)**: Realize buscas inteligentes na web obtendo resultados pré-convertidos.
4. **🗺️ Mapeamento de Sites (`/v2/map`)**: Mapeie todas as sub-páginas e links de um domínio.
5. **🕸️ Crawl Completo (`/v2/crawl`)**: Faça a raspagem em lote de um site inteiro.
6. **📡 Monitoramento (`/v2/monitor`)**: Programe monitoramento recorrente de alterações em páginas web.
7. **📚 Artigos & GitHub (`/v2/search/research/papers`)**: Busque em índices acadêmicos e repositórios.

---

## ⚙️ Variáveis de Ambiente (.env)

Configure suas chaves no arquivo `.env`:

```dotenv
PORT=8000
FIRECRAWL_API_KEY=fc-sua_chave_aqui
```

---

## 🐳 Executando com Docker Compose

Para subir a aplicação inteira em um container Docker:

```bash
docker compose up --build
```

Acesse a interface no seu navegador: `http://localhost:8000`
