from pydantic import BaseModel, Field
from typing import Literal, Optional


class AnalyzeRequest(BaseModel):
    """Schema para requisição de análise de texto"""
    text: str = Field(..., description="Texto a ser analisado")


class AnalyzeResponse(BaseModel):
    """Schema para resposta da análise"""
    category: Optional[str] = Field(None, description="Categoria do texto analisado")
    reply: str = Field(..., description="Resposta gerada pela IA")
    used_text: str = Field(..., description="Texto que foi utilizado na análise")


class EmailAnalysis(BaseModel):
    """Schema para análise de email pela IA"""
    category: Literal["Produtivo", "Improdutivo"] = Field(
        ..., description="Classificação do email"
    )
    reply: str = Field(
        ..., description="Resposta curta e educada adequada à categoria"
    )


class PingResponse(BaseModel):
    """Schema para resposta do ping da LLM"""
    llm: str = Field(..., description="Status da LLM")


class ErrorResponse(BaseModel):
    """Schema para respostas de erro"""
    detail: str = Field(..., description="Descrição do erro")
