# 📄 DOC 01 — Estruturação de Documentação (`docs/`), Testes (`testes/`) e Plano de Trabalho (`plan.md`)

- **Data:** 2026-11-26
- **Sequência:** `doc01.md`
- **Teste correspondente:** [`../testes/teste1.md`](../testes/teste1.md)

---

## 1. Objetivo da Alteração

Organizar a estrutura de documentação e validação do projeto **RAG Document Assistant**, estabelecendo um fluxo padronizado em que toda alteração gere automaticamente documentação sequencial (`docs/doc01.md`, `docs/doc02.md`, ...) e registro de teste sequencial (`testes/teste1.md`, `testes/teste2.md`, ...), pausando ao final para aguardar instruções do usuário.

---

## 2. Arquivos Criados, Movidos e Atualizados

| Ação | Caminho | Descrição |
| :--- | :--- | :--- |
| **Criada (pasta)** | `docs/` | Pasta central para a documentação base (`doc.md`) e histórico sequencial (`doc01.md`, `doc02.md`, ...). |
| **Movido** | `doc.md` $\rightarrow$ `docs/doc.md` | Documentação técnica geral realocada para `docs/` com links relativos ajustados. |
| **Criada (pasta)** | `testes/` | Pasta dedicada ao armazenamento dos arquivos sequenciais de teste (`teste1.md`, `teste2.md`, ...). |
| **Criado** | `plan.md` | Documento de regras obrigatórias para documentação sequencial, testes sequenciais e pausa entre etapas. |
| **Criado** | `docs/doc01.md` | Primeiro registro sequencial documentando esta reorganização. |
| **Criado** | `testes/teste1.md` | Primeiro registro sequencial validando a nova estrutura e integridade dos links. |
| **Atualizado** | `README.md` | Atualizada a árvore do projeto e os links apontando para `docs/doc.md`. |

---

## 3. Detalhes Técnicos

1. **Movimentação sem perda de navegação:** Após mover `doc.md` para `docs/doc.md`, todos os links relativos internos de `docs/doc.md` que referenciavam arquivos da raiz (`config.py`, `rag_engine.py`, `app.py`, `requirements.txt`) foram atualizados com o prefixo `../` para manter a compatibilidade no GitHub e na IDE.
2. **Governança via `plan.md`:** Foram formalizadas 4 regras no arquivo `plan.md`:
   - Geração obrigatória de `docs/docXX.md` em ordem crescente a cada alteração;
   - Geração obrigatória de `testes/testeN.md` em ordem crescente a cada alteração;
   - Checkpoint obrigatório ao final de cada entrega (aguardar instruções do usuário antes do próximo passo);
   - Proibição de registrar segredos ou dados privados nos documentos.

---

## 4. Impactos e Status

- **Impacto no código executável (`app.py`, `rag_engine.py`, `config.py`):** Nenhum. A aplicação permanece inalterada.
- **Status:** Concluído. Aguardando instruções do usuário para o próximo passo.
