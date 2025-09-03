from pathlib import Path
from fastapi.responses import FileResponse


class HomeController:
    """Controller responsável pela página inicial"""

    def __init__(self):
        self.index_path = Path(__file__).parent.parent / "index.html"

    def home(self) -> FileResponse:
        """Retorna a página inicial"""
        return FileResponse(self.index_path)
