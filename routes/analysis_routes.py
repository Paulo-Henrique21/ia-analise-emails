import sys
from pathlib import Path
from fastapi import APIRouter, UploadFile, File
from fastapi.responses import JSONResponse

# Adiciona o diretório raiz ao path
sys.path.append(str(Path(__file__).parent.parent))

from schemas.analysis import AnalyzeRequest, AnalyzeResponse, PingResponse
from controllers.analysis_controller import AnalysisController

router = APIRouter(prefix="/api", tags=["analysis"])
analysis_controller = AnalysisController()


@router.get("/ping-llm", response_model=PingResponse)
def ping_llm() -> PingResponse:
    """Endpoint para testar conectividade com a LLM"""
    return analysis_controller.ping_llm()


@router.post("/analyze", response_model=AnalyzeResponse)
def analyze_text(payload: AnalyzeRequest) -> AnalyzeResponse:
    """Endpoint para análise de texto direto"""
    return analysis_controller.analyze_text(payload)


@router.post("/analyze-file", response_model=AnalyzeResponse)
async def analyze_file(file: UploadFile = File(...)) -> AnalyzeResponse | JSONResponse:
    """Endpoint para análise de arquivo (TXT ou PDF)"""
    return await analysis_controller.analyze_file(file)
