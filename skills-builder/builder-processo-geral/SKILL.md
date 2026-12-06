---
name: builder-processo-geral
description: Use como índice do fluxo de projeto de instalações no AltoQi Builder. Dá a ordem dos passos e diz qual skill chamar em cada etapa.
---
# Processo geral no AltoQi Builder

Uma disciplina por vez, em croqui separado. Nunca misture hidráulica e elétrica.

1. Importar a arquitetura → `builder-importar-dwg`
2. Acertar escala e origem antes de lançar qualquer coisa → `builder-importar-dwg`
3. Limpar o que atrapalha → `builder-limpar-dwg`
4. Hidráulica: `builder-hidro-lancar-pecas` → `builder-hidro-conectar-tubulacao`
5. Elétrica: `builder-eletrica-lancar-pecas` → `builder-eletrica-lancar-tomadas` → `builder-eletrica-circuitos-qd`
6. Processar e conferir → `builder-analisar-projeto`

## Regras
- Decisão de projeto (potência, altura, qual peça) é do projetista. Pergunte antes.
- Antes de salvar, apagar ou sobrescrever, pare e peça confirmação.
- Lance uma peça, confira, e só depois repita nas outras.
- Toda correção do projetista vira regra escrita na skill.

Fonte: Central de Ajuda AltoQi, https://suporte.altoqi.com.br/hc/pt-br
