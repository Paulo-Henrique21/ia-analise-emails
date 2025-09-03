# Email Analysis API

API para análise e classificação de emails corporativos usando IA (OpenAI GPT).

## 🚀 Como usar este projeto

### 1. Clonar o repositório
```bash
git clone https://github.com/seu-usuario/email-analysis-api.git
cd email-analysis-api
```

### 2. Criar ambiente virtual
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependências
```bash
pip install -r requirements.txt
```

### 4. Configurar variáveis de ambiente
Crie um arquivo `.env` na raiz do projeto:
```env
OPENAI_API_KEY=sua_chave_openai_aqui
```

### 5. Executar localmente
```bash
uvicorn app:app --reload
```

Acesse: http://localhost:8000

## 📋 Endpoints da API

- `GET /` - Interface web para testes
- `POST /api/analyze` - Análise de texto direto
- `POST /api/analyze-file` - Upload e análise de arquivo (TXT/PDF)
- `GET /api/ping-llm` - Teste de conectividade com IA

## 🌐 Deploy no Render

### 1. Preparação
- Faça fork/push do código para seu GitHub
- Tenha sua chave da OpenAI em mãos

### 2. Deploy
1. Acesse [render.com](https://render.com) e conecte seu GitHub
2. Clique em "New" → "Web Service"
3. Selecione seu repositório
4. O Render detectará automaticamente que é uma aplicação Python/FastAPI
5. Clique em "Create Web Service"

### 3. Variável de ambiente
No painel do Render, adicione:
```
OPENAI_API_KEY=sua_chave_openai_aqui
```

## 🧪 Como testar

### Teste via interface web:
1. Acesse a URL da aplicação
2. Cole um texto de email
3. Clique em "Analisar"

### Teste via API:
```bash
curl -X POST "http://localhost:8000/api/analyze" \
  -H "Content-Type: application/json" \
  -d '{"text": "Preciso verificar o status do meu pedido #12345"}'
```

## 📁 Estrutura do Projeto

```
├── app.py                 # Aplicação principal FastAPI
├── index.html            # Interface web
├── controllers/          # Lógica de negócio
│   ├── analysis_controller.py
│   └── home_controller.py
├── routes/              # Rotas da API
│   ├── analysis_routes.py
│   └── home_routes.py
├── schemas/             # Modelos Pydantic
│   └── analysis.py
├── services/            # Serviços (IA, arquivos)
│   ├── ai_service.py
│   └── file_service.py
├── requirements.txt     # Dependências Python
├── .env               # Variáveis de ambiente (criar)
├── .gitignore         # Arquivos ignorados pelo Git
└── README.md          # Este arquivo
```

## 🛠 Tecnologias utilizadas

- **FastAPI** - Framework web moderno para Python
- **OpenAI GPT** - Modelo de IA para classificação
- **LangChain** - Framework para aplicações com IA
- **Pydantic** - Validação de dados
- **PyPDF** - Processamento de arquivos PDF
- **Uvicorn** - Servidor ASGI

## 📝 Funcionalidades

- ✅ Classificação automática de emails (Produtivo/Improdutivo)
- ✅ Geração de respostas automáticas adequadas
- ✅ Suporte a upload de arquivos TXT e PDF
- ✅ Interface web intuitiva para testes
- ✅ API REST documentada automaticamente
- ✅ Deploy fácil no Render

