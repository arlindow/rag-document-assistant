# 📄 DOC 03 — Exibição dos Documentos da Base de Conhecimento na UI

- **Data:** 2026-11-26
- **Sequência:** `doc03.md`
- **Teste correspondente:** [`../testes/teste3.md`](../testes/teste3.md)

---

## 1. Objetivo da Alteração

Permitir que o usuário visualize diretamente na interface web (Streamlit) quais documentos PDF já estão indexados e servindo como base de conhecimento para o provedor de IA selecionado (`OpenAI` ou `Gemini`), exibindo nome do arquivo, número de páginas distintas e total de fragmentos indexados.

---

## 2. Arquivos Modificados e Criados

| Ação | Caminho | Resumo das Mudanças |
| :--- | :--- | :--- |
| **Alterado** | [`../rag_engine.py`](../rag_engine.py) | Adicionada a função `list_indexed_documents(provider)` e centralizada a sanitização de nomes de arquivos em `_sanitize_filename()`. |
| **Alterado** | [`../app.py`](../app.py) | Adicionada a seção **📚 Base de conhecimento** na barra lateral e o painel expansível **📚 Base de conhecimento ativa** no topo da área principal, atualizados automaticamente após a indexação. |
| **Alterado** | [`../README.md`](../README.md) | Documentada a nova funcionalidade na lista de recursos principais. |
| **Alterado** | [`doc.md`](doc.md) | Atualizadas as seções `5.2` (`rag_engine.py`) e `5.3` (`app.py`) com a listagem da base de conhecimento. |
| **Criado** | [`doc03.md`](doc03.md) | Este registro sequencial de documentação. |
| **Criado** | [`../testes/teste3.md`](../testes/teste3.md) | Registro sequencial de testes automatizados e validação de prontidão para GitHub. |

---

## 3. Detalhes Técnicos

### 3.1. Leitura local sem dependência de chave de API (`rag_engine.py`)
- `list_indexed_documents(provider)` consulta os metadados da coleção diretamente via `chromadb.PersistentClient(path=str(CHROMA_DIR))`.
- **Vantagens:**
  - Não instancia clientes de embeddings nem consome API externa para apenas listar os documentos;
  - Permite inspecionar a base de qualquer provedor mesmo que sua chave de API não esteja configurada;
  - Verifica se `CHROMA_DIR` e a coleção existem antes de abrir, evitando criar pastas ou coleções vazias indevidamente;
  - Agrupa os fragmentos por `file_hash` (com fallback para o nome sanitizado) contabilizando total de fragmentos e páginas distintas, retornando em ordem alfabética.

### 3.2. Exibição na Interface (`app.py`)
- **Na barra lateral (`st.sidebar`):** Logo após o bloco de upload e processamento de PDFs, exibe a seção `📚 Base de conhecimento` com os arquivos indexados para o provedor ativo (refletindo imediatamente novos PDFs assim que o processamento termina).
- **Na área principal:** Exibe um `st.expander` compacto indicando a quantidade de documentos ativos na base (ou um aviso orientando o envio de PDFs caso a coleção esteja vazia).
- **Segurança:** A leitura da base é protegida com `try/except Exception` e `logger.exception(...)`, exibindo mensagem amigável na UI sem vazar exceções técnicas.

---

## 4. Impactos e Status

- **Compatibilidade com o fluxo de indexação e chat:** 100% compatível (compartilha o mesmo cliente `PersistentClient` padrão utilizado pelo `langchain-chroma`).
- **Status:** Concluído. Aguardando instruções do usuário para o próximo passo.
