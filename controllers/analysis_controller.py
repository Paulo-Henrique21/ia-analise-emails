import sys
from pathlib import Path
from fastapi import UploadFile
from fastapi.responses import JSONResponse

# Adiciona o diretório raiz ao path
sys.path.append(str(Path(__file__).parent.parent))

from schemas.analysis import AnalyzeRequest, AnalyzeResponse, PingResponse
from services.ai_service import get_ai_service
from services.file_service import FileService


class AnalysisController:
    """Controller responsável pela lógica de análise de texto"""

    def __init__(self):
        self.ai_service = get_ai_service()
        self.file_service = FileService()

    def ping_llm(self) -> PingResponse:
        """Faz ping na LLM para testar conectividade"""
        llm_status = self.ai_service.ping()
        return PingResponse(llm=llm_status)

    def analyze_text(self, payload: AnalyzeRequest) -> AnalyzeResponse:
        """Analisa texto fornecido diretamente"""
        # Valida e sanitiza entrada
        text = (payload.text or "").strip()
        if not text:
            return AnalyzeResponse(
                category=None,
                reply="Nenhum texto enviado.",
                used_text=""
            )

        # Classifica o texto usando IA
        result = self.ai_service.classify(text)
        
        return AnalyzeResponse(
            category=result["category"],
            reply=result["reply"],
            used_text=text
        )

    async def analyze_file(self, file: UploadFile) -> AnalyzeResponse | JSONResponse:
        """Analisa arquivo enviado pelo usuário"""
        # Lê o arquivo
        file_data = await file.read()
        
        # Processa o arquivo para extrair texto
        content, error = self.file_service.process_file(file, file_data)
        
        if error:
            return JSONResponse(
                status_code=400,
                content={"detail": error}
            )

        # Classifica o conteúdo usando IA
        result = self.ai_service.classify(content)
        
        return AnalyzeResponse(
            category=result["category"],
            reply=result["reply"],
            used_text=content
        )
