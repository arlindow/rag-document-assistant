# 📚 RAG Document Assistant

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1.x-1C3C3C?logo=langchain&logoColor=white)
![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector_Store-FF6F00)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-FF4B4B?logo=streamlit&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-gpt--4.1--mini-412991?logo=openai&logoColor=white)
![Google Gemini](https://img.shields.io/badge/Google_Gemini-Flash-4285F4?logo=google&logoColor=white)

Aplicação de **Inteligência Artificial Generativa** baseada em **RAG (*Retrieval-Augmented Generation*)** para leitura, indexação vetorial e consulta conversacional sobre documentos PDF com citação exata de fontes e páginas.

> 📖 **Documentação Completa e Guia de Estudos:** Confira o arquivo [**`docs/doc.md`**](docs/doc.md) para a explicação detalhada da arquitetura, código linha por linha, diagnóstico de performance e o guia comparativo entre **RAG, Fine-Tuning e MCP (Model Context Protocol)**.

---

## ✨ Principais Funcionalidades

- **🔄 Multi-Provedor (OpenAI & Google Gemini):** Alterne entre modelos de linguagem e embeddings da OpenAI e do Google Gemini diretamente pela barra lateral da interface.
- **🗄️ Isolamento de Coleções Vetoriais:** Cada provedor mantém sua própria coleção persistente no **ChromaDB** (`rag_openai_v1` e `rag_gemini_001_v1`), evitando colisão entre espaços semânticos de dimensões diferentes.
- **⚡ Indexação Incremental e Deduplicação por Hash (`SHA-256`):** Identifica automaticamente arquivos já processados e, caso um upload grande seja interrompido, retoma a indexação apenas a partir dos fragmentos pendentes.
- **🛡️ Resiliência a Limites de Cota (Erro `429`):** Processamento em lotes (*batches*) com barra de progresso em tempo real e *exponential backoff* automático para respeitar limites de requisição da API (especialmente na camada gratuita do Google AI Studio).
- **📌 Rastreabilidade e Citação de Fontes:** Apresenta os trechos exatos recuperados, o nome do arquivo PDF e o número da página utilizada para fundamentar cada resposta.
- **📚 Visualização da Base de Conhecimento na UI:** Lista automaticamente na barra lateral e na área principal todos os PDFs já indexados para o provedor selecionado (com contagem de páginas e fragmentos).
- **🔒 Defesa contra Prompt Injection Indireto:** `SystemPrompt` configurado para tratar o conteúdo dos PDFs estritamente como dados e responder apenas com base no contexto fornecido.

---

## 🏗️ Arquitetura do Sistema

```mermaid
flowchart LR
    subgraph Ingestão ["1. Fluxo de Indexação"]
        PDF["📄 Upload PDF"] --> Split["✂️ Chunking\n(1000 chars / 200 overlap)"]
        Split --> Emb["🔢 Embeddings\n(OpenAI / Gemini)"]
        Emb --> Chroma[("🗄️ ChromaDB Local")]
    end

    subgraph Consulta ["2. Fluxo de Pergunta e Resposta"]
        Q["💬 Pergunta"] --> Search["🔍 Busca Semântica\n(Top-K = 4)"]
        Chroma -.-> Search
        Search --> LLM["🤖 LLM + Contexto\n(OpenAI / Gemini)"]
        LLM --> Ans["✅ Resposta + Citações"]
    end
```

---

## 📂 Estrutura do Projeto

```text
rag-document-assistant/
├── app.py               # Interface web conversacional (Streamlit)
├── rag_engine.py        # Motor RAG: extração de PDF, chunking, embeddings, busca e geração
├── config.py            # Configurações de modelos, caminhos e compatibilidade MSVC no Windows
├── requirements.txt     # Dependências do projeto
├── plan.md              # Regras de documentação sequencial, testes e checkpoints
├── .env.example         # Modelo de configuração de variáveis de ambiente
├── .gitignore           # Regras de proteção contra envio de segredos e bancos locais
├── README.md            # Apresentação rápida do repositório
├── docs/                # Documentação técnica geral (doc.md) e histórico sequencial (doc01.md, ...)
└── testes/              # Registros e validações sequenciais de testes (teste1.md, ...)
```

---

## 🚀 Como Executar Localmente

### 1. Pré-requisitos
- **Python 3.11+** instalado
- **Windows:** [Microsoft Visual C++ Redistributable (x64)](https://learn.microsoft.com/cpp/windows/latest-supported-vc-redist) atualizado (necessário para as extensões nativas do ChromaDB)
- Pelo menos uma chave de API:
  - [Google AI Studio (Gemini API Key)](https://aistudio.google.com/apikey) *(possui camada gratuita)*, ou
  - [OpenAI Platform (OpenAI API Key)](https://platform.openai.com/api-keys)

### 2. Clonar o repositório e criar o ambiente virtual

```powershell
# Clonar o repositório
git clone <URL_DO_SEU_REPOSITORIO>
cd rag-document-assistant

# Criar o ambiente virtual
py -m venv .venv

# Ativar o ambiente virtual (Windows PowerShell)
.\.venv\Scripts\Activate.ps1
# (Ou no Linux/macOS: source .venv/bin/activate)

# Instalar as dependências
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 3. Configurar as variáveis de ambiente (`.env`)

Copie o arquivo de exemplo [`.env.example`](.env.example) para `.env`:

```powershell
Copy-Item .env.example .env
```

Edite o arquivo `.env` e insira sua(s) chave(s) de API:

```env
OPENAI_API_KEY=sua_chave_openai_aqui
GOOGLE_API_KEY=sua_chave_gemini_aqui
```

### 4. Iniciar a aplicação

```powershell
python -m streamlit run app.py
```

Acesse no navegador: **`http://localhost:8501`**

---

## 🧭 Roadmap de Estudos e Evolução

Este projeto faz parte de uma trilha prática de Engenharia de IA focada em **RAG**, **Fine-Tuning** e **MCP (Model Context Protocol)**:

- [x] **Etapa Atual:** Sistema RAG local funcional com LangChain, ChromaDB, Streamlit, suporte multi-provedor (OpenAI/Gemini) e indexação resiliente em lotes.
- [ ] **Próximo Passo — Otimização de Performance e Latência:**
  - Atualização da cadeia de modelos e fallbacks em [`config.py`](config.py).
  - Cache de recursos em memória (`@st.cache_resource`) para o cliente ChromaDB, Embeddings e LLM.
  - Respostas em tempo real via *Streaming* (`st.write_stream`).
  - Desacoplamento entre provedor de *Embeddings* e provedor de *Chat*.
- [ ] **Evolução 2 — Advanced RAG:** Busca híbrida (`BM25` + vetorial) e *Cross-Encoder Reranking*.
- [ ] **Evolução 3 — Servidor MCP (`FastMCP`):** Expor a busca documental e o índice do ChromaDB como *Tools* e *Resources* padronizados via **Model Context Protocol**.
- [ ] **Evolução 4 — Dataset para Fine-Tuning (SFT / LoRA):** Geração de logs estruturados (`JSONL`) de interações validadas para ajuste fino de estilo e comportamento pedagógico.

Para detalhes técnicos sobre cada etapa, consulte a [Seção 7 e Seção 8 do `docs/doc.md`](docs/doc.md#7-diagnóstico-de-performance-e-próximo-passo-otimização-de-latência).

---

## 🛡️ Segurança e Privacidade

- O arquivo `.env` e a pasta `chroma_db/` são ignorados pelo Git via [`.gitignore`](.gitignore).
- Arquivos `*.pdf` colocados na pasta do projeto também estão bloqueados no [`.gitignore`](.gitignore) para evitar o envio acidental de documentos privados ou corporativos ao GitHub.
