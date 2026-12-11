---
name: builder-eletrica-lancar-pecas
description: Use para lançar pontos de luz, comandos (interruptores) e demais peças elétricas no croqui do AltoQi Builder, além dos condutos entre pontos. Disciplina elétrica apenas.
---

# Lançar peças elétricas (luz, comandos, condutos) no AltoQi Builder

Disciplina **elétrica** (não misturar com hidráulica). Marca **[confirmado]** x **[a confirmar no teste]**.

## Ordem de referência do projeto elétrico [confirmado]
Config → **pontos de luz e comandos** → tomadas → quadros e circuitos → condutos e fiação → pranchas.
(Sequência de referência; validar no teste.)

## Lançar lâmpada [confirmado no artigo "lancar-lampada", ago/2026]
1. Guia **Lançamento › grupo Rede** → definir a **Posição** (teto).
2. **Lançamento › Pontos › Lâmpada** → clicar o ponto de inserção no croqui.
3. Janela **Peça**: escolher peça e simbologia (preferir simbologia com campos: mostra potência/circuito/comando).
4. Definir o **ponto diretor** → **Enter** encerra. Repetir por lâmpada.

## Lançar interruptor e criar o comando [confirmado no artigo]
1. **Rede › Posição = Média**.
2. **Pontos › Interruptor simples** (ou paralelo de entrada/saída, sensor de presença = Posição Alta).
3. Ponto de inserção → janela Peça → ponto diretor.
4. Com o cursor de mira, **clicar todas as lâmpadas** que ele aciona → **Enter** (cria o comando).
- Paralelo de saída: basta clicar uma das lâmpadas. Bipolar/relé fotoelétrico: Pontos › Ponto › Outros pontos de comando.

## Circuitos (resumo; detalhes em builder-eletrica-circuitos-qd)
- **Operações › Exibir › Gerenciador** → pavimento › rede Elétrica › QD → botão direito **Adiciona circuito** → preencher → OK.
- Botão direito no circuito → **Definir circuito** → selecionar só as **lâmpadas** (não os interruptores) ou todas as tomadas → Enter.

### Confirmado no projeto-teste (Builder 2026, 29/11/2026)
- Abrir o croqui: duplo clique em **Fiação** na árvore Edificação → aba "Pavimento - Fiação", arquitetura de fundo; aparece a guia **LANÇAMENTO**.
- Grupo Rede já vem: Elétrica / altura 275 / Posição **Teto**.
- Botão **Lâmpada** = ícone de lâmpada no meio do grupo Pontos (tooltip "Adiciona uma lâmpada").
- Sequência real da barra: clique no ponto → painel **Peça** abre à direita ("Biblioteca BIM - Elétrica", padrão **Ponto de luz - 10 W**) → "Caixa - Ponto diretor" (clique ao lado) → "Caixa - Posição" → **Enter** encerra.
- Potência da lâmpada é decisão de projeto: perguntar ao projetista, não assumir os 10 W do padrão.
- **Escolher a potência:** durante o comando, depois do 1º clique, clicar no item (ex.: "Ponto de luz - 24 W") no painel Peça. O último escolhido vira o padrão dos próximos.
- **Trocar a peça de uma lâmpada já lançada:** selecionar a lâmpada (janela com dois cliques em volta do símbolo; clique direto às vezes não pega) e clicar o item novo no painel Peça. O rótulo muda na hora.
- O Medir fica na guia **Desenhos**; o Lâmpada na guia **Lançamento**.

## REGRAS DO PROJETISTA para interruptores (29/11/2026)
1. **Lançar EXATAMENTE onde o arquiteto sinalizou**, no mesmo ponto do símbolo dele (só levando a caixa pra dentro da parede mais próxima). Não deslocar "pro lado" nem escolher outro trecho de parede. Liberdade pra escolher o lugar **só quando o projetista pedir**. (Em 29/11/2026 ele teve que ajustar à mão os interruptores que ficaram fora do ponto exato.)
2. **Duas teclas no mesmo ponto = interruptor duplo**, não dois interruptores separados (ex.: Sala + Varanda na mesma porta).
3. **Ler a legenda do arquiteto:** "2 TECLAS - 1 THREE-WAY" e dois pontos no mesmo cômodo = **paralelo** (three-way): **Interruptor paralelo de entrada** num ponto e **paralelo de saída** no outro (ex.: Quarto: porta + cabeceira da cama).
4. Toda caixinha fica dentro da parede (Direção pra dentro da parede).
- **Onde achar:** Lançamento › **Conjunto** (seta embaixo do botão) lista as combinações numa caixa só: "(2x) Interruptor simples" (duplo), "Interruptor paralelo de entrada + Interruptor simples", "Interruptor paralelo de saída + Interruptor simples", "(2x) Interruptor paralelo de entrada" etc. A legenda do arquiteto "2 TECLAS - 1 THREE-WAY" corresponde a "paralelo + simples".
- Paralelo avulso: Ponto › Interruptor paralelo de entrada / de saída (o de saída só precisa clicar uma das lâmpadas).
- O submenu "Outros pontos de comando" do menu Ponto não abre com hover/seta pelo computer-use.
- **Fluxo do duplo (confirmado 29/11/2026):** Conjunto › "(2x) Interruptor simples" → Linha de referência → Direção (pra dentro da parede) → Ponto diretor → a barra pede **por tecla**: "Interruptor simples (1) - Selecione o ponto" → clicar as lâmpadas da tecla 1 → Enter → "Interruptor simples (2)..." → lâmpadas da tecla 2 → Enter. Peça: "Interruptor simples - 2 teclas".
- **Paralelo:** Ponto › Interruptor paralelo de entrada (peça "Interruptor paralelo - 1 tecla"), clicar as lâmpadas → Enter; depois Ponto › Interruptor paralelo de saída no outro ponto, clicar **uma** lâmpada do mesmo comando → Enter.
- **Mira do cursor:** o Builder desenha linhas de mira que passam pelo cursor; ao medir a linha da parede com zoom de tela, **tirar o mouse de perto antes** pra não confundir a mira com a parede.
- **Lâmpada fora da tela durante a seleção:** o scroll afasta o zoom ancorado no cursor; pra trazer o que está em cima, rolar com o cursor na parte de **baixo** da tela (e vice-versa).
- projeto-teste, resultado final: a WC; b Cozinha (sob o símbolo do arquiteto); c Quarto = paralelo de entrada na porta + paralelo de saída na cabeceira; d+e = duplo na porta Sala/Varanda (sob o símbolo do arquiteto).

## Interruptores: JEITO CERTO (projetista gravado na tela, 29/11/2026)
**Erro que cometi:** clicar o interruptor em cima do símbolo do arquiteto ou num ponto livre. A caixa fica solta no ambiente, fora da parede. O projetista reprovou.
**Fluxo certo (caixa na parede):**
1. Ponto › **Interruptor simples**. A barra já abre em **"Caixa - Posição (Distância)"**, com um valor na caixa (2.375). **Não clicar no desenho aqui** (clique = ponto livre). Aceitar a distância (o afastamento da caixa em relação à parede).
2. **"Caixa - Posição (Linha de referência)"** → com **zoom bem alto**, clicar a **linha da parede** onde vai a caixa (ao lado da porta, lado da maçaneta).
3. **"Caixa - Posição (Direção)"** → clicar **PRA DENTRO DA PAREDE** (na direção da outra face), **nunca pro lado do cômodo**. **REGRA: toda caixinha fica DENTRO da parede.** Clicar pro lado do cômodo deixa a caixa fora da parede (erro que o projetista corrigiu 2 vezes em 29/11/2026).
4. **"Caixa - Ponto diretor"** → clique na direção do cômodo.
5. **"Caixa - Posição (0 sel)"** → afastar o zoom, clicar as lâmpadas do comando (1 sel, 2 sel) → **Enter**.
- Resultado: a caixa fica em cima da linha da parede.
- "Distância": Enter aceita (confirmado pelo projetista). Depois do 1º interruptor o comando já abre direto em "Linha de referência".
- **O clique na Linha de referência tem que cair EXATAMENTE em cima da linha** (2 px fora e o Builder ignora). Medir a linha com zoom de tela antes, e clicar longe de outras linhas (símbolos do arquiteto passam linhas verticais por cima da parede).
- Captura usada: só Ponto próximo + Perpendicular. Restaurar o padrão no fim.
- Lâmpadas fora da tela durante a seleção: rolar o mouse pra trás (scroll) funciona. **Não usar o botão Enquadrar no meio do comando**: ele digita "ta" na linha de comando e dá "Informação inválida".
- **Validado no projeto-teste (29/11/2026):** a WC (parede do WC ao lado da porta), b Cozinha e c Quarto (um de cada lado da mesma parede, junto à porta do quarto), d Sala (feito pelo projetista) e e Varanda (ao lado do d, na mesma parede). Todas as caixas ficaram dentro da parede.

## Interruptores: primeira tentativa (ERRADA, só pra histórico)
1. **Rede › Posição = Média** (altura vira 120). O combo é ruim de clicar: abrir, conferir qual item ficou destacado e clicar nele; **não usar Enter** pra confirmar, porque Enter fora de comando **repete o último comando** (abriu "Caixa - Posição" sozinho). Se acontecer, Esc Esc.
2. **Lançamento › Pontos › Ponto (menu de seta embaixo do botão) › Interruptor simples**. O menu também tem paralelo de entrada/saída, intermediário, sensor de presença e campainha.
3. Clicar o local do interruptor → painel Peça abre com **"Interruptor sensor temporizado" como padrão** → escolher **"Interruptor simples - 1 tecla"** (vira padrão depois).
4. "Caixa - Ponto diretor" → clique ao lado.
5. "Caixa - Posição (0 sel)" → clicar cada lâmpada que ele comanda (o contador sobe: 1 sel, 2 sel) → **Enter**.
6. Resultado: interruptor e lâmpadas ganham a mesma letra de comando (a, b, c...).
- projeto-teste: a = WC, b = Cozinha, c = Quarto, d = Sala, e = Varanda (interruptor junto ao da Sala). **Three-way (paralelo) que o arquiteto marcou não foi feito**: confirmar com o projetista quais pontos são paralelos.
- (Nota antiga de 29/11 dizia que `open_application` abria 2ª instância; em 11/12/2026 ele só trouxe a janela pra frente. Conferir com screenshot.)

## Quantidade de lâmpadas por ambiente (critério usado no projeto-teste, 29/11/2026)
- **Áreas:** calibrar a tela com o Medir (dois pontos livres numa área vazia: cm por pixel) e tirar as dimensões internas dos cômodos da imagem ampliada. Precisão de poucos %, suficiente pra contagem.
- **Método dos lúmens:** N = E × A ÷ (Φ × u × fm), arredondando pra cima a partir de ~0,5, e **no mínimo 1 ponto por cômodo** (NBR 5410).
- Premissas usadas (confirmar com o projetista e o catálogo da lâmpada): LED 24 W ≈ 2.000 lm; u × fm = 0,5; E = sala/quarto 150 lx, cozinha 300 lx, banheiro 200 lx, varanda 100 lx.
- Resultado no projeto-teste: Sala 13,1 m² → 2; Quarto 10,4 → 2; Cozinha 6,3 → 2; WC 3,8 → 1; Varanda 2,9 → 1. Total 8 × 24 W.
- Posicionar: 1 lâmpada → centro do cômodo; 2 → a 1/4 e 3/4 do lado maior.

## Lançar condutos entre pontos [confirmado]
1. Grupo **Conduto › Conduto**: traça o trecho entre dois pontos (lâmpada, quadro, tomada).
2. **Conduto reto**: no grupo Conduto (QiBuilder 2019+).
3. Existe **lançamento automático** de condutos (ver `builder-eletrica-circuitos-qd` e a lacuna do console AUTOLANC).

## Eletrocalhas/perfilados
- Lançados por comandos próprios (grupos Eletrocalha/Perfilado); método de instalação nas propriedades do circuito/quadro (Gerenciador).

## Verificação
- Após processar, conferir pelos MCP de leitura (`list_qd`, `get_qd`, `list_circuitos`, `get_circuitos`).

## A confirmar no teste
- Comando de console para lançamento (não documentado). A UI de lâmpadas, interruptores e condutos já foi confirmada no projeto-teste.

## Fontes AltoQi
- Condutos manuais (projeto Fiação): https://suporte.altoqi.com.br/hc/pt-br/articles/115001820153
- Condutos retos: https://suporte.altoqi.com.br/hc/pt-br/articles/115004990553
- Eletrocalhas e conexões: https://suporte.altoqi.com.br/hc/pt-br/articles/115003037954
- Perfilados e conexões: https://suporte.altoqi.com.br/hc/pt-br/articles/360007837053
