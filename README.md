# KimiaAI

FastAPI API service with ChromaDB, LangChain, and auto-generated Swagger (OpenAPI 3) from DTOs.

## Features

- 🤖 AI-powered text processing with LangChain
- 📊 Vector database with ChromaDB
- 📄 Document processing (PDF, DOCX, Excel, etc.)
- 🔍 OCR capabilities with Tesseract
- 📚 Auto-generated API documentation
- 🐳 Docker support for easy deployment

## Quick Start with Docker

### Prerequisites
- Docker and Docker Compose installed
- API keys for OpenAI/OpenRouter

### Setup
1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd kimia-ai-core
   ```

2. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your API keys and configuration
   ```

3. **Start services**
   ```bash
   docker-compose up -d --build
   ```

4. **Access the application**
   - API: http://localhost:8000
   - Documentation: http://localhost:8000/docs
   - ChromaDB: http://localhost:8001

### Docker Commands
```bash
# Start services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down

# Rebuild and restart
docker-compose up -d --build
```

## Local Development Setup

### Prerequisites
- Python 3.11+
- Tesseract OCR

### Setup
1. **Create virtual environment**
   ```bash
   python -m venv venv
   source ./venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your API keys and configuration
   ```

4. **Run the application**
   ```bash
   python main.py
   ```

## Environment Variables

Key environment variables to configure in `.env`:

```env
# API Configuration
API_TITLE=KimiaAI
BASE_URL=http://localhost:8000
SECRET_KEY=your-secret-key

# AI Services
OPENAI_API_KEY=your-openai-api-key
OPENROUTER_API_KEY=your-openrouter-api-key
MODEL_NAME=deepseek/deepseek-r1-distill-llama-70b:free

# ChromaDB Configuration
CHROMA_USE_HTTP=false  # Set to true for Docker
CHROMA_URL=chroma:8000
CHROMA_PERSIST_DIR=database/chroma_db
CHROMA_COLLECTION_NAME=kimia_collection

# Processing Settings
CHUNK_SIZE=500
CHUNK_OVERLAP=100
EMBEDDING_MODEL=text-embedding-3-small
```

## Development

### Code Formatting
```bash
ruff format
```

### Linting and Error Fixing
```bash
ruff check --fix
```

### API Documentation

Visit `http://localhost:8000/docs` for interactive API documentation (Swagger UI).

## Project Structure

```
kimia-ai-core/
├── app/
│   ├── routers/          # API endpoints
│   ├── services/         # Business logic
│   ├── models/           # Data models
│   ├── utils/            # Utility functions
│   └── prompts/          # AI prompts
├── database/
│   └── chroma_db/        # Vector database storage
├── storage/              # File storage
├── documents/            # Document processing
├── main.py              # Application entry point
├── config.py            # Configuration management
├── requirements.txt     # Python dependencies
├── docker-compose.yml   # Docker services
└── Dockerfile          # Container configuration
```

## API Endpoints

- `/api/commands` - Command processing
- `/api/ideas` - Idea generation
- `/api/bio` - Bio processing
- `/api/captions` - Caption generation
- `/api/taglines` - Tagline creation
