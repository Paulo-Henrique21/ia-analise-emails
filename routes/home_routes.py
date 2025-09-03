import sys
from pathlib import Path
from fastapi import APIRouter
from fastapi.responses import FileResponse

# Adiciona o diretório raiz ao path
sys.path.append(str(Path(__file__).parent.parent))

from controllers.home_controller import HomeController

router = APIRouter()
home_controller = HomeController()


@router.get("/")
def home() -> FileResponse:
    """Rota para página inicial"""
    return home_controller.home()
