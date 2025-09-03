import io
from typing import Tuple, Optional
from fastapi import UploadFile


class FileService:
    """Serviço responsável pelo processamento de arquivos"""

    @staticmethod
    def process_file(file: UploadFile, file_data: bytes) -> Tuple[Optional[str], Optional[str]]:
        """
        Processa um arquivo e extrai seu conteúdo de texto.
        
        Returns:
            Tuple[Optional[str], Optional[str]]: (conteúdo, erro)
        """
        content_type = (file.content_type or "").lower()
        filename = (file.filename or "").lower()
        content = ""

        try:
            # Processa arquivos de texto (.txt ou content-type text/*)
            if content_type.startswith("text/") or filename.endswith(".txt"):
                content = FileService._process_txt(file_data)

            # Processa arquivos PDF (.pdf ou content-type application/pdf)
            elif content_type in ("application/pdf", "application/x-pdf") or filename.endswith(".pdf"):
                content = FileService._process_pdf(file_data)

            else:
                return None, "Formato não suportado. Envie .txt ou .pdf."

            if not content.strip():
                return None, "Arquivo sem conteúdo de texto."

            return content, None

        except Exception as e:
            return None, f"Erro ao processar arquivo: {str(e)}"

    @staticmethod
    def _process_txt(file_data: bytes) -> str:
        """Processa arquivo de texto"""
        try:
            return file_data.decode("utf-8", errors="ignore")
        except Exception:
            raise Exception("Falha ao decodificar TXT.")

    @staticmethod
    def _process_pdf(file_data: bytes) -> str:
        """Processa arquivo PDF"""
        try:
            from pypdf import PdfReader
            reader = PdfReader(io.BytesIO(file_data))
            pages = []
            for page in reader.pages:
                pages.append(page.extract_text() or "")
            content = "\n".join(pages).strip()
            
            if not content:
                raise Exception("Não foi possível extrair texto do PDF (pode ser escaneado/sem texto).")
            
            return content
        except Exception as e:
            raise Exception(f"Falha ao ler PDF: {e}")
