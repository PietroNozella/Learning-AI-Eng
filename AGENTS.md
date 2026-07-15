# AGENTS.md

## Objetivo do projeto
Me tornar engenheiro de software especializado em construir sistemas de IA confiáveis, avaliáveis, seguros e operáveis em produção. Este repositório registra estudos, exercícios, projetos e decisões técnicas ao longo de 12 meses.

## Stack
- Python
- FastAPI
- PostgreSQL + pgvector
- Redis
- Docker Compose
- Pytest
- TypeScript

## Arquitetura
- `projects/`: projetos completos com src, testes e docs
- `exercises/`: exercícios isolados por tópico
- `notes/`: resumos e referências de estudo
- `journal/`: diário semanal de progresso
- `templates/`: modelos para ADRs, postmortem e README de projetos

## Regras de trabalho
- Antes de alterar código, explique o plano e liste os arquivos afetados.
- Faça mudanças pequenas e focadas.
- Não adicione dependências sem justificar e pedir aprovação.
- Não altere contratos públicos sem atualizar testes e documentação.
- Não use credenciais reais.
- Não desabilite testes para fazer o pipeline passar.
- Prefira soluções simples a abstrações prematuras.
- Toda correção de bug deve incluir um teste de regressão.
- Toda funcionalidade deve possuir critérios de aceite verificáveis.

## Verificações obrigatórias
- Executar testes.
- Executar lint.
- Executar type checking.
- Revisar possíveis falhas de segurança.
- Informar limitações e riscos residuais.

## Formato da resposta
1. Resumo do entendimento.
2. Plano.
3. Arquivos afetados.
4. Mudanças executadas.
5. Testes executados e resultados.
6. Riscos e limitações.
