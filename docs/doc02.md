# 📄 DOC 02 — Hardening de Segurança, Privacidade e Fixação de Dependências

- **Data:** 2026-11-26
- **Sequência:** `doc02.md`
- **Teste correspondente:** [`../testes/teste2.md`](../testes/teste2.md)

---

## 1. Objetivo da Alteração

Aplicar os 4 ajustes de segurança, privacidade e estabilidade identificados na auditoria pré-GitHub para deixar o repositório totalmente pronto para versionamento público seguro:

1. Remover referências a softwares de terceiros/antivírus local no carregamento de DLL do Windows (`config.py`, `docs/doc.md` e `README.md`);
2. Eliminar a exposição de exceções brutas na interface web, passando a registrar detalhes técnicos via `logging` (`app.py`);
3. Reforçar a separação de privilégios contra *Prompt Injection Indireto*, movendo o contexto recuperado dos PDFs para `HumanMessage` delimitado por tags XML e sanitizando nomes de arquivos (`rag_engine.py`);
4. Fixar faixas de versões compatíveis para todas as dependências em `requirements.txt`.

---

## 2. Arquivos Modificados e Criados

| Ação | Caminho | Resumo das Mudanças |
| :--- | :--- | :--- |
| **Alterado** | [`../config.py`](../config.py) | Removidos caminhos de antivírus e navegadores de terceiros de `_ensure_windows_msvc_runtime()`, mantendo apenas os caminhos do próprio ambiente Python (`sys.prefix` e `.venv`). |
| **Alterado** | [`../app.py`](../app.py) | Adicionado `logging` estruturado; separação entre erros esperados de validação (`ValueError`, exibidos com `st.warning`) e falhas inesperadas (`Exception`, registradas com `logger.exception` e apresentadas com mensagem genérica segura na UI). |
| **Alterado** | [`../rag_engine.py`](../rag_engine.py) | Mantido `SystemMessage` apenas com instruções confiáveis; movido o contexto dos PDFs para `HumanMessage` delimitado por `<documentos>...</documentos>` e `<pergunta>...</pergunta>`; sanitização de nomes de arquivos (`Path(...).name` + remoção de quebras de linha e caracteres especiais `<>``). |
| **Alterado** | [`../requirements.txt`](../requirements.txt) | Fixadas faixas compatíveis (`>=versão_testada,<próxima_major`) para todos os 10 pacotes do projeto. |
| **Alterado** | [`../README.md`](../README.md) | Adicionado o pré-requisito oficial do **Microsoft Visual C++ Redistributable (x64)** para usuários Windows. |
| **Alterado** | [`doc.md`](doc.md) | Sincronizados trechos de `config.py`, `requirements.txt`, diagrama de sequência, descrição de `ask_question` e seção de troubleshooting. |
| **Criado** | [`doc02.md`](doc02.md) | Este registro sequencial de documentação. |
| **Criado** | [`../testes/teste2.md`](../testes/teste2.md) | Registro sequencial de testes automatizados e auditoria de prontidão para GitHub. |

---

## 3. Detalhes Técnicos das Correções

### 3.1. Remoção de Fingerprinting de Ambiente (`config.py`)
- Verificou-se que `.venv/Lib/site-packages/chromadb/msvcp140.dll` já existe localmente no ambiente Python.
- Foram removidos todos os caminhos externos de antivírus e navegadores de terceiros, reduzindo a superfície de carregamento de DLLs via `ctypes.CDLL` exclusivamente ao ambiente Python e documentando o instalador oficial da Microsoft no `README.md`.

### 3.2. Tratamento Seguro de Exceções (`app.py`)
- Erros de negócio/validação (`ValueError`) continuam orientando o usuário (ex.: arquivo não é PDF válido, PDF sem texto extraível, variável de ambiente ausente).
- Qualquer outra exceção (`Exception`) é gravada com *traceback* completo via `logger.exception(...)`, exibindo apenas uma mensagem genérica segura na interface do Streamlit sem vazar caminhos internos, headers HTTP ou detalhes de SDK.

### 3.3. Defesa em Profundidade contra Prompt Injection (`rag_engine.py`)
- `SystemMessage` passou a conter exclusivamente instruções confiáveis do sistema.
- O texto extraído dos PDFs (dados não confiáveis) foi isolado em `HumanMessage` dentro de `<documentos>...</documentos>`, separado da pergunta do usuário em `<pergunta>...</pergunta>`.
- Nomes de arquivo em metadados (`source`) são sanitizados tanto na indexação quanto na leitura/exibição.

### 3.4. Fixação de Versões (`requirements.txt`)
- Todos os 10 pacotes agora possuem limites inferior (versão validada no ambiente) e superior (`<próxima_major`, ou `<0.5.0` para `langchain-community`), prevenindo quebras silenciosas e reduzindo risco de *supply chain*.

---

## 4. Impactos e Prontidão para Versionamento

- **Impacto funcional:** Mantém 100% do comportamento esperado (importação do ChromaDB no Windows testada com sucesso).
- **Prontidão para GitHub:** Todos os arquivos versionáveis foram auditados e estão limpos, seguros e prontos para o primeiro commit via Git CLI (mantendo `.env`, `chroma_db/` e `.venv/` bloqueados pelo `.gitignore`).
- **Status:** Concluído. Aguardando instruções do usuário para o próximo passo.
