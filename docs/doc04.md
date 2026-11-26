# 📄 DOC 04 — Guia de Versionamento, Tags e Releases (`v1.0.0` e Evoluções)

- **Data:** 2026-11-26
- **Sequência:** `doc04.md`
- **Teste correspondente:** [`../testes/teste4.md`](../testes/teste4.md)

---

## 1. Objetivo da Alteração

Adicionar à documentação principal ([`doc.md`](doc.md)) as diretrizes e instruções práticas para criação de versões, tags anotadas no Git e Releases no GitHub adotando **Semantic Versioning (SemVer)** a partir da versão **`v1.0.0`**, servindo de referência contínua para todas as evoluções futuras do projeto.

---

## 2. Arquivos Modificados e Criados

| Ação | Caminho | Resumo das Mudanças |
| :--- | :--- | :--- |
| **Alterado** | [`doc.md`](doc.md) | Adicionada a **Seção 10 — Versionamento, Tags e Releases (SemVer)** (com atualização do Sumário) contendo regras SemVer a partir da `v1.0.0`, passo a passo em PowerShell, publicação de Releases no GitHub e comandos úteis de manutenção. |
| **Criado** | [`doc04.md`](doc04.md) | Este registro sequencial de documentação. |
| **Criado** | [`../testes/teste4.md`](../testes/teste4.md) | Registro sequencial de validação dos links, âncoras, estrutura Markdown e privacidade. |

---

## 3. Detalhes Técnicos

### 3.1. Estrutura adicionada em `docs/doc.md`
- **Sumário:** Incluído o item `10. Versionamento, Tags e Releases (SemVer)` com suas 4 subseções (`10.1` a `10.4`).
- **Seção 10.1:** Tabela de critérios SemVer (`MAJOR.MINOR.PATCH`) com `v1.0.0` como marco estável inicial e exemplos mapeados diretamente ao roadmap do projeto (otimizações, Advanced RAG e MCP), além da recomendação de alinhamento com o fluxo do [`../plan.md`](../plan.md).
- **Seção 10.2:** Comandos Git em PowerShell para conferência da branch `main`, criação de tag anotada (`git tag -a`), validação local (`git tag -n`, `git show`) e envio remoto (`git push origin <tag>`).
- **Seção 10.3:** Instruções para publicação de Releases no GitHub pela interface web e via GitHub CLI (`gh release create`).
- **Seção 10.4:** Comandos auxiliares para listagem ordenada (`--sort=-v:refname`), levantamento de commits entre versões (`git log v1.0.0..HEAD --oneline`) e remoção/correção de tags locais e remotas.

---

## 4. Impactos e Próximos Passos

- **Impacto no código-fonte:** Nenhum (alteração exclusivamente documental).
- **Próximo passo pendente (aguardando instrução do usuário):** Commitar as alterações documentais na `main` e criar/enviar a tag `v1.0.0` quando autorizado.
- **Status:** Concluído. Aguardando instruções do usuário para o próximo passo.
