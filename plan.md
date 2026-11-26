# 📋 Plano de Trabalho, Documentação e Testes (`plan.md`)

Este arquivo define as regras obrigatórias de governança, documentação sequencial e registro de testes para todas as alterações realizadas no projeto **RAG Document Assistant**.

---

## 1. Estrutura Organizacional

```text
rag-document-assistant/
├── docs/                # Documentação base (doc.md) e registros sequenciais (doc01.md, doc02.md, ...)
│   ├── doc.md           # Documentação técnica geral e guia de estudos
│   ├── doc01.md         # Registro da alteração 01
│   └── ...
├── testes/              # Planos, evidências e registros sequenciais de testes (teste1.md, teste2.md, ...)
│   ├── teste1.md        # Registro de teste da alteração 01
│   └── ...
└── plan.md              # Este documento de regras e fluxo de execução
```

---

## 2. Regras Obrigatórias a Cada Alteração

Sempre que qualquer alteração for realizada no projeto (código, configuração, arquitetura, dependências ou estrutura de arquivos), o fluxo abaixo **DEVE** ser seguido rigorosamente:

### Regra 1 — Gerar Documentação em Sequência (`docs/docXX.md`)
1. Verifique os arquivos existentes na pasta `docs/`.
2. Identifique o maior número sequencial no formato `docXX.md` (dois dígitos: `doc01.md`, `doc02.md`, `doc03.md`, ...).
3. Crie o próximo arquivo da sequência (`doc(N+1).md`) sem sobrescrever documentos anteriores (e mantendo `docs/doc.md` como guia principal).
4. Cada documento `docs/docXX.md` deve conter:
   - **Data e identificação** da alteração;
   - **Objetivo** da mudança solicitada;
   - **Arquivos criados, movidos, alterados ou removidos**;
   - **Descrição técnica** do que foi feito e justificativa;
   - **Impactos e próximos passos pendentes** (sem executá-los automaticamente).

### Regra 2 — Gerar Registro de Teste em Sequência (`testes/testeN.md`)
1. Verifique os arquivos existentes na pasta `testes/`.
2. Identifique o maior número sequencial no formato `testeN.md` (`teste1.md`, `teste2.md`, `teste3.md`, ...).
3. Crie o próximo arquivo da sequência (`teste(N+1).md`) correspondente à alteração realizada.
4. Cada arquivo `testes/testeN.md` deve conter:
   - **Referência** ao documento de alteração correspondente (ex.: `docs/doc01.md`);
   - **Objetivo da validação**;
   - **Cenários / Casos de teste** executados (ou comandos de verificação);
   - **Resultado esperado vs. Resultado obtido**;
   - **Status final** (`APROVADO`, `PENDENTE` ou `FALHOU`).

### Regra 3 — Aguardar Instruções para o Próximo Passo (Checkpoint Obrigatório)
- Após concluir a alteração solicitada e gerar os arquivos sequenciais correspondentes (`docs/docXX.md` e `testes/testeN.md`), **encerre o ciclo atual**, apresente um resumo objetivo do que foi feito e **aguarde instruções explícitas do usuário antes de iniciar o próximo passo**.
- Nunca antecipe etapas futuras do roadmap sem autorização.

### Regra 4 — Segurança e Privacidade (GitHub Safe)
- **Nunca** registre chaves de API, tokens, credenciais do `.env`, caminhos pessoais sensíveis ou trechos privados de documentos PDF/ChromaDB dentro de `docs/` ou `testes/`.

---

## 3. Convenção de Nomenclatura

| Tipo | Pasta | Padrão de Nome | Exemplos |
| :--- | :--- | :--- | :--- |
| Documentação base | `docs/` | `doc.md` | `docs/doc.md` |
| Documentação sequencial | `docs/` | `docXX.md` (zero à esquerda até 09) | `docs/doc01.md`, `docs/doc02.md`, `docs/doc03.md` |
| Registros de teste | `testes/` | `testeN.md` | `testes/teste1.md`, `testes/teste2.md`, `testes/teste3.md` |
