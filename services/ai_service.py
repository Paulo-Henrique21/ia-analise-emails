import os
import sys
from typing import Optional
from pathlib import Path
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate

# Adiciona o diretório raiz ao path
sys.path.append(str(Path(__file__).parent.parent))

from schemas.analysis import EmailAnalysis

load_dotenv()


class AIService:
    """Serviço responsável pela integração com IA para análise de texto"""
    
    def __init__(self, model: str = "gpt-4o-mini", temperature: float = 0):
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY não definido no .env")

        self.llm = ChatOpenAI(model=model, temperature=temperature, api_key=api_key)
        # Configura structured output com Pydantic
        self.structured_llm = self.llm.with_structured_output(EmailAnalysis)
        self.chain = self._create_prompt() | self.structured_llm

    def _create_prompt(self) -> ChatPromptTemplate:
        """Cria o prompt template para análise"""
        system_message = (
            "Você é um classificador de e-mails corporativos. "
            "Objetivo: rotular o e-mail como 'Produtivo' quando há pedido de ação, dúvida específica, "
            "solicitação de status/atualização, envio de documentos para análise (ex.: comprovante, fatura, contrato), "
            "ou qualquer conteúdo que demande resposta/operação do time. "
            "Rotule como 'Improdutivo' quando for cumprimento/felicitação/agradecimento simples, "
            "mensagens genéricas sem pedido concreto, respostas automáticas (fora do escritório), "
            "assinaturas/rodapés sem conteúdo útil, spam/marketing não relacionado. "
            "Em casos ambíguos, priorize 'Produtivo' se houver pergunta direta, verbo de solicitação "
            "(ex.: 'poderiam verificar', 'preciso de', 'gostaria de saber'), ou referência a protocolo/caso. "
            "A resposta (reply) deve ser curta, educada e adequada à categoria: "
            "— Produtivo: confirme recebimento, indique próximo passo, peça dados úteis (ex.: nº de protocolo, CPF do cadastro, anexo faltante). "
            "— Improdutivo: agradeça e encerre de forma cordial, sem prometer ações. "
            "Saída ESTRITA no schema definido (Pydantic) — nada de explicações fora do JSON."
        )

        return ChatPromptTemplate.from_messages([
            ("system", system_message),
            ("human", "Classifique e gere uma resposta para o e-mail abaixo, respeitando o schema.\n\nE-mail:\n{email_text}"),
        ])

    def ping(self) -> str:
        """Testa a conexão com a LLM"""
        msg = self.llm.invoke("Responda exatamente: OK")
        return msg.content

    def classify(self, email_text: str) -> dict:
        """Classifica o texto usando IA"""
        if not email_text or not email_text.strip():
            return {"category": None, "reply": "Nenhum texto enviado."}

        result = self.chain.invoke({"email_text": email_text.strip()})
        
        # Converte resultado para dicionário (compatível com Pydantic v1 e v2)
        if hasattr(result, "model_dump"):
            data = result.model_dump()
        elif hasattr(result, "dict"):
            data = result.dict()
        else:
            data = dict(result)

        return {"category": data["category"], "reply": data["reply"]}


# Instância singleton
_ai_instance: Optional[AIService] = None


def get_ai_service() -> AIService:
    """Retorna a instância singleton do serviço de IA"""
    global _ai_instance
    if _ai_instance is None:
        _ai_instance = AIService()
    return _ai_instance
