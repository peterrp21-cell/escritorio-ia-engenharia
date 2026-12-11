---
name: builder-hidro-lancar-pecas
description: Use para lançar peças hidrossanitárias (aparelhos sanitários, louças, pontos de utilização) no croqui hidráulico/sanitário do AltoQi Builder. Disciplina hidráulica apenas.
---

# Lançar peças hidrossanitárias no AltoQi Builder

Disciplina **hidráulica/sanitária** (não misturar com elétrica). Marca **[confirmado]** x **[a confirmar no teste]**.

## Lançamento manual de peça [confirmado]
1. No croqui da disciplina (ex.: sanitário), usar **Lançamento › grupo Pontos › Aparelho sanitário** (ou o comando da peça desejada).
2. Posicionar a peça no ambiente.
3. Escolher a peça específica na janela **Peça** (à direita).

## Lançamento automático por ambiente [confirmado]
1. Criar um **Detalhe**: aba **Operações › Inserir detalhe**, definindo 3 pontos que cubram o ambiente.
2. Dentro do detalhe aparece o grupo **Lançamento hidráulico/sanitário** com os comandos automáticos.
3. Para automatizar de verdade, cadastrar **composições** (posição da peça, ramais, registros, materiais).

## Depois de lançar
- Conectar à rede: ver `builder-hidro-conectar-tubulacao`.
- Legenda/indicação de peça: comando **Indicação peça** (grupo Conexão).

## Verificação
- **Não há MCP de leitura para hidráulica.** A conferência é **visual** e pelo **Processar** (ver `builder-analisar-projeto`).

## A confirmar no teste
- Nomes das peças e composições disponíveis no projeto-teste.
- Fluxo exato do automático por ambiente na versão instalada.
- Se existe comando de **console** para lançar peças (não documentado).

## Fontes AltoQi
- Lançamento automático só dentro de detalhe: https://suporte.altoqi.com.br/hc/pt-br/articles/115000829073
- Aparelho sanitário (ex.: ralo seco): https://suporte.altoqi.com.br/hc/pt-br/articles/360004388073
- Composições para lançamento automático: https://suporte.altoqi.com.br/hc/pt-br/articles/360040888314
- Indicação/legenda de peça: https://suporte.altoqi.com.br/hc/pt-br/articles/115003354914
