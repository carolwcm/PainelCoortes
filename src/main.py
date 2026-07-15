from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from starlette.responses import FileResponse
import os
from contextlib import asynccontextmanager
from dotenv import load_dotenv

load_dotenv()

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("Iniciando PainelCoortes...")
    yield
    # Shutdown
    print("Encerrando PainelCoortes...")

app = FastAPI(
    title="PainelCoortes API",
    description="Backend monolítico para o Painel de Coortes.",
    version="1.0.0",
    lifespan=lifespan,
)

# Roteadores da API
from .routers import leito, exame, status, relatorio
app.include_router(leito.router)
app.include_router(exame.router)
app.include_router(status.router)
app.include_router(relatorio.router)

# Servir frontend Vue
dist_path = os.path.join(os.path.dirname(__file__), "static", "dist")

if os.path.exists(dist_path):
    # Montar assets
    assets_path = os.path.join(dist_path, "assets")
    if os.path.exists(assets_path):
        app.mount("/assets", StaticFiles(directory=assets_path), name="assets")
    
    app.mount("/static", StaticFiles(directory=dist_path), name="static")

@app.get("/api/health")
async def health_check():
    return {"status": "ok", "project": "PainelCoortes"}

@app.get("/{full_path:path}")
async def serve_frontend(full_path: str):
    if full_path.startswith("api"):
        raise HTTPException(status_code=404, detail="Rota de API não encontrada")
    
    index_path = os.path.join(dist_path, "index.html")
    if os.path.exists(index_path):
        return FileResponse(index_path)
    return {"error": "Frontend build não encontrado. Execute o build no diretório frontend."}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
