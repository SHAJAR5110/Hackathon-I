# RAG Pipeline Project Template

## Directory Structure
```
rag-project/
├── pyproject.toml
├── uv.lock
├── .python-version
├── README.md
├── .gitignore
├── .env.example
├── src/
│   ├── __init__.py
│   ├── embeddings/
│   │   ├── __init__.py
│   │   └── embedder.py
│   ├── retrieval/
│   │   ├── __init__.py
│   │   └── retriever.py
│   ├── generation/
│   │   ├── __init__.py
│   │   └── generator.py
│   ├── pipeline/
│   │   ├── __init__.py
│   │   └── rag.py
│   └── utils/
│       ├── __init__.py
│       └── config.py
├── data/
│   ├── documents/
│   ├── vectorstore/
│   └── README.md
├── scripts/
│   ├── ingest.py
│   ├── query.py
│   └── evaluate.py
├── tests/
│   └── test_rag.py
└── app/
    └── api.py
```

## pyproject.toml
```toml
[project]
name = "rag-project"
version = "0.1.0"
description = "Production RAG pipeline"
requires-python = ">=3.11"
dependencies = [
    "langchain>=0.1.0",
    "openai>=1.0.0",
    "chromadb>=0.4.0",
    "sentence-transformers>=2.2.0",
    "fastapi>=0.104.0",
    "uvicorn>=0.24.0",
    "pydantic>=2.5.0",
    "pydantic-settings>=2.1.0",
    "python-dotenv>=1.0.0",
    "tiktoken>=0.5.0",
    "pypdf>=3.17.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=7.4.0",
    "pytest-asyncio>=0.21.0",
    "httpx>=0.25.0",
    "ruff>=0.1.0",
]
```

## src/pipeline/rag.py
```python
from pathlib import Path
from typing import List, Dict, Optional
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Chroma
from langchain.chat_models import ChatOpenAI
from langchain.chains import RetrievalQA
from pydantic import BaseModel, Field

class RAGConfig(BaseModel):
    """RAG pipeline configuration."""
    openai_api_key: str
    documents_dir: Path
    persist_directory: Path
    model_name: str = "gpt-4"
    chunk_size: int = 1000
    chunk_overlap: int = 200
    temperature: float = 0.0
    top_k: int = 4

class RAGPipeline:
    """Production RAG pipeline."""
    
    def __init__(self, config: RAGConfig) -> None:
        self.config = config
        
        # Initialize embeddings
        self.embeddings = OpenAIEmbeddings(
            openai_api_key=config.openai_api_key
        )
        
        # Initialize LLM
        self.llm = ChatOpenAI(
            temperature=config.temperature,
            model_name=config.model_name,
            openai_api_key=config.openai_api_key,
        )
        
        self.vectorstore: Optional[Chroma] = None
        self.qa_chain: Optional[RetrievalQA] = None
    
    def ingest_documents(self) -> None:
        """Ingest documents and create vector store."""
        from langchain.document_loaders import DirectoryLoader, PDFLoader
        from langchain.text_splitter import RecursiveCharacterTextSplitter
        
        # Load documents
        loader = DirectoryLoader(
            str(self.config.documents_dir),
            glob="**/*.pdf",
            loader_cls=PDFLoader,
        )
        documents = loader.load()
        
        # Split documents
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=self.config.chunk_size,
            chunk_overlap=self.config.chunk_overlap,
        )
        splits = splitter.split_documents(documents)
        
        # Create vector store
        self.vectorstore = Chroma.from_documents(
            documents=splits,
            embedding=self.embeddings,
            persist_directory=str(self.config.persist_directory),
        )
    
    def load_vectorstore(self) -> None:
        """Load existing vector store."""
        self.vectorstore = Chroma(
            persist_directory=str(self.config.persist_directory),
            embedding_function=self.embeddings,
        )
    
    def setup_qa_chain(self) -> None:
        """Setup QA chain."""
        if self.vectorstore is None:
            raise ValueError("Vector store not initialized")
        
        retriever = self.vectorstore.as_retriever(
            search_kwargs={"k": self.config.top_k}
        )
        
        self.qa_chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            retriever=retriever,
            return_source_documents=True,
        )
    
    def query(self, question: str) -> Dict:
        """Query the RAG system."""
        if self.qa_chain is None:
            raise ValueError("QA chain not initialized")
        
        result = self.qa_chain({"query": question})
        
        return {
            "answer": result["result"],
            "sources": [
                {
                    "content": doc.page_content,
                    "metadata": doc.metadata,
                }
                for doc in result.get("source_documents", [])
            ]
        }
```

## app/api.py
```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from src.pipeline.rag import RAGPipeline, RAGConfig
from pathlib import Path
import os

app = FastAPI(title="RAG API")

# Initialize RAG pipeline
config = RAGConfig(
    openai_api_key=os.getenv("OPENAI_API_KEY"),
    documents_dir=Path("./data/documents"),
    persist_directory=Path("./data/vectorstore"),
)

rag = RAGPipeline(config)
rag.load_vectorstore()
rag.setup_qa_chain()

class Query(BaseModel):
    question: str

class Response(BaseModel):
    answer: str
    sources: List[Dict]

@app.post("/query", response_model=Response)
async def query(query: Query) -> Response:
    """Query the RAG system."""
    try:
        result = rag.query(query.question)
        return Response(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health():
    """Health check."""
    return {"status": "healthy"}
```

## scripts/ingest.py
```python
from pathlib import Path
from src.pipeline.rag import RAGPipeline, RAGConfig
import os

def main() -> None:
    config = RAGConfig(
        openai_api_key=os.getenv("OPENAI_API_KEY"),
        documents_dir=Path("./data/documents"),
        persist_directory=Path("./data/vectorstore"),
    )
    
    rag = RAGPipeline(config)
    
    print("Ingesting documents...")
    rag.ingest_documents()
    print("Ingestion complete!")

if __name__ == "__main__":
    main()
```

## .env.example
```bash
OPENAI_API_KEY=your_openai_key_here
COHERE_API_KEY=your_cohere_key_here  # Optional for reranking
```

## Setup Instructions
```bash
# Create project
uv init rag-project
cd rag-project

# Install dependencies
uv sync

# Setup environment
cp .env.example .env
# Edit .env with your API keys

# Add documents to data/documents/

# Ingest documents
uv run python scripts/ingest.py

# Start API server
uv run uvicorn app.api:app --reload

# Query
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"question": "What is in the documents?"}'
```