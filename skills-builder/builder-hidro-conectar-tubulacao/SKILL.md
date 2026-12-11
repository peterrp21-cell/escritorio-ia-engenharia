---
name: builder-hidro-conectar-tubulacao
description: Use para conectar peças hidrossanitárias por tubulação no AltoQi Builder — lançar condutos, inserir conexões em um trecho e resolver avisos de tubo/conexão solta. Disciplina hidráulica apenas.
---

# Conectar tubulação hidrossanitária no AltoQi Builder

Disciplina **hidráulica/sanitária** (não misturar com elétrica). Marca **[confirmado]** x **[a confirmar no teste]**.

## Lançar o tubo (conduto) [confirmado]
1. A partir da peça/ponto, usar **grupo Conduto › Conduto** e traçar o trecho até o próximo ponto.
2. Para trechos verticais, seguir o padrão de lançamento vertical (em planta ou em corte).

## Inserir uma conexão num trecho [confirmado]
1. Usar **grupo Conexão › Conexão** e clicar **sobre o tubo** onde a conexão deve ficar.
2. O programa **divide o tubo em dois** naquele ponto.
3. **Dois conectores não ligam direto**: precisa sobrar um **tubo curto** entre eles.

## Avisos comuns e como resolver [confirmado]
- **"Não existe tubo ligado a esta conexão"**: a conexão aparece como círculo. Lançar o **conduto** a partir daquele ponto.
- **"Não existe fluxo de saída"** (possível final de rede): usar **Inverter sentido**, ou apagar o trecho solto e redesenhar com **captura** ligada.

## Verificação
- Sem MCP para hidráulica: conferir **visualmente** e por **Processar** (sinaliza pressão). Ver `builder-analisar-projeto`.

## A confirmar no teste
- Grupos/nomes exatos (Conexão x Pontos) na versão instalada.
- Comando de **console** para lançar conduto/conexão (não documentado).

## Fontes AltoQi
- Tubo/conexão solta e comando Conexão: https://suporte.altoqi.com.br/hc/pt-br/articles/360000215513
- Sem fluxo de saída (final de rede): https://suporte.altoqi.com.br/hc/pt-br/articles/360000219233
- Sifão com curvas (conduto): https://suporte.altoqi.com.br/hc/pt-br/articles/14815949955863
- Trecho vertical (planta): https://suporte.altoqi.com.br/hc/pt-br/articles/360034074174
