import sys
from pathlib import Path
from fastapi import FastAPI

# Adiciona o diretório atual ao path
sys.path.append(str(Path(__file__).parent))

from routes.home_routes import router as home_router
from routes.analysis_routes import router as analysis_router

# Criar a aplicação FastAPI
app = FastAPI(
    title="Email Analysis API",
    description="API para análise e classificação de emails corporativos",
    version="1.0.0"
)

# Registrar as rotas
app.include_router(home_router)
app.include_router(analysis_router)

