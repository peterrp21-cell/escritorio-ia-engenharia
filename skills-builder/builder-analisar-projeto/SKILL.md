---
name: builder-analisar-projeto
description: Use para processar, verificar erros e analisar resultados de um projeto no AltoQi Builder (processamento/dimensionamento, verificação de traçado, triângulos de alerta, quadro de cargas). Serve a hidráulico e elétrico.
---

# Analisar/processar projeto no AltoQi Builder

Rodar o dimensionamento, achar erros e ler resultados. Marca **[confirmado]** x **[a confirmar no teste]**.

## Processar [confirmado]
1. Ir em **Operações › grupo Dimensionamento › Processar**.
2. Rodar após qualquer alteração que afete o cálculo (peça nova, troca de diâmetro, novo circuito).
3. Na caixa, escolher processar **todos os projetos da edificação** ou **só a disciplina do croqui atual**.
4. No hidráulico, o processamento sinaliza problemas de **pressão**.

## Verificar erros [confirmado]
1. Ao processar, o programa checa inconsistências; se houver, abre a janela **Verificação de traçado**.
2. Comando **Verificar traçado**: `Operações › grupo Fiação` (elétrica).
3. **Triângulos**: amarelo = aviso (não impede); vermelho = interrompe o cálculo.
4. Fiação não inserida ao processar = erro de traçado (triângulos).

## Analisar resultados [confirmado]
- **Verificar diâmetro / Dimensionar condutos**: mostra seção recomendada.
- Elétrica: resultados no **quadro de cargas** + **relatório de dimensionamento de circuitos**.
- Para conferir elétrica por fora, usar os MCP de leitura (ver `builder-eletrica-circuitos-qd`).

## A confirmar no teste
- Lista real de mensagens no projeto-teste.
- Parâmetros de convergência (Arquivo › Configurações) se o cálculo não fechar.

## Fontes AltoQi
- Processar dimensionamento: https://suporte.altoqi.com.br/hc/pt-br/articles/115001514773
- Verificar traçado: https://suporte.altoqi.com.br/hc/pt-br/articles/115004990474
- Fiação não inserida (triângulos): https://suporte.altoqi.com.br/hc/pt-br/articles/115000833954
- Verificar diâmetro: https://suporte.altoqi.com.br/hc/pt-br/articles/115009241167
- Relatório de circuito: https://suporte.altoqi.com.br/hc/pt-br/articles/360009610693
