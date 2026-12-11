---
name: builder-eletrica-lancar-tomadas
description: Use para lançar tomadas (uso geral e específico) no croqui elétrico do AltoQi Builder, incluindo esquemas de ligação e conjuntos de pontos. Disciplina elétrica apenas.
---

# Lançar tomadas no AltoQi Builder

Disciplina **elétrica** (não misturar com hidráulica). Marca **[confirmado]** x **[a confirmar no teste]**.

## Lançar a tomada [confirmado]
1. Guia **Lançamento › grupo Pontos › botão da tomada** desejada.
2. Posicionar o ponto no ambiente.
3. Escolher o **esquema de ligação** compatível:
   - 2P+T: **F+N** ou **F+F**.
   - Trifásica: **3P+T** vs **Tomada 1 (3P+T)** conforme 3F+N ou 3F.

## Regras do projetista para tomadas (29/11/2026)
- Mesmos cuidados dos interruptores (ver `builder-eletrica-lancar-pecas`): **ponto exato do símbolo do arquiteto**, caixa **dentro da parede** (Direção pra dentro), altura conforme a legenda.
- **Tomada no mesmo lugar de interruptor → uma caixa só** com o conjunto do cadastro (ex.: tomada + interruptor simples = "Interruptor simples + Tomada 2P+T"). Se o cadastro não tiver a combinação, deixar separado.
- Legenda do arquiteto no projeto-teste: triângulo vazado = **baixa**; triângulo cortado por linha = **média**; triângulo com linha e base = **alta**. "2x"/"3x" = quantidade de tomadas no ponto.

## Fluxo certo de tomada (projetista gravado na tela, 30/11/2026)
1. **Ligar "Ponto paralelo"** na barra de status (ícone perto do campo "3,00"; tooltip "Liga/desliga a captura do ponto paralelo"). **É isso que ativa o modo pela parede.** Desligado, o comando abre em "Caixa - Posição" (modo livre) e a caixa fica fora/em cima da parede (meu erro de 30/11).
2. Escolher a peça: Lançamento › Conjunto › "(Nx) Tomada 2P+T" (ou Ponto › Tomada 2P+T pra 1).
3. No painel **Peça**, escolher a variante pela **altura da legenda**: ex. "Pontos de força - Uso geral - 2P+T 20A (3) - média" / "- alta" / "- baixa". A altura vem no nome da peça.
4. "Caixa - Posição (Distância)" 2.375 → **Enter**.
5. "Linha de referência" → clicar EXATAMENTE na linha da parede, no ponto do símbolo do arquiteto.
6. "Direção" → **pra dentro da parede**.
7. "Ponto diretor" → pro lado do ambiente.
8. O comando volta pra "Linha de referência" pra lançar a próxima. **Esc** pra encerrar.
- Exemplo do projetista: 3x média na parede esquerda da Sala.
- **Cuidado com a linha de referência:** o símbolo do arquiteto tem linhas próprias (base do triângulo, haste). Clicar nelas aceita como "linha de referência" e a caixa fica fora da parede. A parede é a linha **branca**; o símbolo é **amarelo**. Conferir com zoom de tela (mouse longe) antes.
- **Peças de uso específico no cadastro** (painel Peça, depois do 1º clique): "Uso específico - Geladeira (média)", "Microondas", "Torneira elétrica", "Balcão quente", "Carregador carro elétrico"; uso geral "2P+T 10A - média", "2P+T 10A 600/1000 W - média", "2P+T 20A - média". Usar a de uso específico quando o ponto do arquiteto for de um equipamento (geladeira, micro-ondas).
- **Navegação:** o scroll do mouse às vezes para de dar zoom no Builder. Usar os botões da barra de status: **Afastar (F2)** e **Zoom (F5)**, este por área (dois cliques nos cantos). Enquadrar = Alt+F7.
- **Trocar interruptor por conjunto com tomada:** dar Zoom (F5) no ponto, apagar só a caixa do interruptor (janela cruzada + Delete), lançar o conjunto na **mesma face e mesmo eixo** (clicar a linha branca uns px ao lado da linha amarela do símbolo pra não pegar a amarela), Direção pra dentro, diretor pro ambiente, e refazer a seleção das lâmpadas (por tecla, no duplo). Peças geradas: "Interruptor simples e Tomada hexagonal", "Interruptor paralelo e Tomada hexagonal", "Interruptor simples 2 teclas e Tomada hex…".
- **Durante a seleção de lâmpadas, afastar com a tecla F2** (o botão Enquadrar/Afastar no meio do comando pode digitar comando).
- **Variantes de altura:** a "(3x) Tomada 2P+T" só tem a variante **média** no cadastro (2P+T 20A (3) - média). Se a legenda pedir baixa, lançar média e avisar o projetista pra ajustar.
- Dois pontos no mesmo lugar sem conjunto (ex.: paralelo de saída + 3x): lançar a tomada separada na mesma face, logo acima da caixa do interruptor.
- **projeto-teste (30/11):** lançadas 2x média no Quarto (parede esquerda e parede do armário), 2x média no WC e Geladeira (média) na cozinha; o 3x média da Sala foi o projetista que lançou.

## Tomadas especiais / uso específico (projetista gravado, 30/11/2026)
1. **Rede › Posição = Alta** (altura vira 220) antes de lançar, quando o símbolo for alto (chuveiro, ar, micro-ondas).
2. **Ponto › Tomada 2P+T** (mesmo comando das comuns; com "Ponto paralelo" ligado).
3. Linha de referência (face da parede) → Direção pra dentro → **no painel Peça, escolher a peça de uso específico** → Ponto diretor.
4. **O painel Peça filtra pela posição:** em **Alta** aparecem Chuveiro 5400/6800/7500 W, Condicionador de ar Split 7000/9000/12000/18000/22000/30000 BTU e uso geral 2P+T 10A 200/600/1000 W - alta. **Geladeira e Microondas só aparecem em Média.**
5. projeto-teste: **Chuveiro 7500 W** no WC (projetista), **Ar Split 18000 BTU** no Quarto (projetista, rótulo ARC18000 1630 W), **Micro-ondas** na cozinha = "2P+T 10A - 1000 W - alta" (eu; a peça "Microondas" do cadastro é média e o símbolo do arquiteto é alto → confirmar com o projetista).
- Potência/BTU é decisão de projeto: usar o que o projetista indicar.
- Em **Baixa** o painel mostra: Bombas (1/4 a 3 cv), Entrada USB, **Fogão 4/5/6 bocas**, Fogão de indução 2/4 bocas, Geladeira, Lavadora de louça/roupa, Secadora, Balcão quente, uso geral 2P+T 10A/20A baixa. Rolar a lista (scroll no painel). Símbolo de fogão do arquiteto (triângulo com círculo junto ao cooktop) → peça Fogão com o nº de bocas do desenho.
- **Ponto de referência = onde clica na linha.** Clicar a linha da parede **colado ao eixo** do símbolo (2–5 px ao lado da haste amarela); clicar 15–20 px longe desloca a caixa pra fora do ponto do arquiteto.
- Dois pontos empilhados no mesmo lugar sem conjunto (ex.: Mic alta + 2x média): lançar o segundo **colado à caixa do primeiro**, na mesma parede.
- projeto-teste: cozinha = Mic (1000 W alta) + 2x média ao lado + Fogão 5 bocas (FOG5 3300 W, baixa); Sala = 2x média do 127V/220V.

## Conjuntos disponíveis no cadastro (Builder 2026, Lançamento › Conjunto)
Com tomada: "Interruptor simples + Tomada 2P+T"; "(2x)/(3x) Interruptor simples + Tomada 2P+T"; "Interruptor paralelo de entrada + Tomada 2P+T"; "(2x)/(3x) Interruptor paralelo de entrada + Tomada 2P+T"; idem paralelo de saída; "Interruptor paralelo de entrada + Interruptor simples + Tomada 2P+T"; "Interruptor paralelo de saída + Interruptor simples + Tomada 2P+T"; "Pulsador de campainha + Tomada 2P+T"; "(2x)/(3x)/(4x) Tomada 2P+T".
Só interruptores: (2x)…(6x) simples; (2x)/(3x) paralelo de entrada/saída; paralelo + (1x/2x) simples; (2x)/(3x) inteligente.
**Não existe interruptor + 2 ou mais tomadas** → nesse caso, conjunto do interruptor + caixa separada "(Nx) Tomada 2P+T".

## Vários pontos na mesma caixa [confirmado]
- Usar o comando **Conjunto**, ex.: **"(2x) Tomada 2P+T"**.
- Se o conjunto não existir, cadastrar antes.

## Depois de lançar [confirmado]
1. Associar as tomadas a um **circuito** (ver `builder-eletrica-circuitos-qd`).
2. Lançar **condutos/fiação** entre os pontos (ver notas de condutos na skill de circuitos).
3. **Processar** (ver `builder-analisar-projeto`).

## Verificação
- Depois de processar e definir circuitos, conferir pelos MCP de leitura (`list_qd`, `get_qd`, `list_circuitos`, `get_circuitos`).

## A confirmar no teste
- Nomes/menus exatos na versão instalada.
- Lançamento via **console** (não documentado em artigo).

## Fontes AltoQi
- Como lançar tomadas: https://suporte.altoqi.com.br/hc/pt-br/como-lan%C3%A7ar-tomadas-no-altoqi-builder
- Mais de um ponto na mesma caixa: https://suporte.altoqi.com.br/hc/pt-br/articles/360001383133
- Tomadas 2P+T (finalização/processar): https://suporte.altoqi.com.br/hc/pt-br/articles/115001994314
- Tomada dupla (conjunto): https://suporte.altoqi.com.br/hc/pt-br/articles/360001434413
