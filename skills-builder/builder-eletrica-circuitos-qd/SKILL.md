---
name: builder-eletrica-circuitos-qd
description: Use para criar circuitos, associar pontos e montar o Quadro de Distribuição (QD) no AltoQi Builder, e para conferir o resultado pelos MCP de leitura de QD/circuitos. Disciplina elétrica apenas.
---

# Circuitos e Quadro de Distribuição (QD) no AltoQi Builder

Disciplina **elétrica** (não misturar com hidráulica). Marca **[confirmado]** x **[a confirmar no teste]**.

## Lançar o QD (artigo 360002446793, abr/2026 + teste projeto-teste 06/12/2026)
1. **Lançamento › Rede › Posição/Altura**: QD em **Posição Direta, Altura 150** (não deixar em Baixa/30, que é o que sobra das tomadas).
2. **Lançamento › grupo Quadro › Esquema** (combo "3F+N"): escolher conforme a alimentação (bifásico 127/220 = **2F+N**).
3. **Quadro de distribuição** (seta do botão › "Quadro de distribuição"; o menu também tem medição, transformador e transferência automática).
4. Ponto de inserção → painel **Peça** (compatível com o esquema e o nº de disjuntores) → ponto diretor → Enter.
5. Depois: Operações › Exibir › **Gerenciador** › botão direito no QD › Propriedades.
- **Jeito do projetista (gravado 06/12/2026):** o QD também entra pelo modo pela parede (Ponto paralelo): "Quadro de distribuição - Posição" → "Posição (Distância) 2.375" → Linha de referência → Direção (pra dentro da parede) → Ponto diretor. [a confirmar: o que ele fez pra passar de "Posição" pra "Posição (Distância)"; no meu teste o QD abriu em modo livre.]
- **Peça:** no painel Peça, trocar a biblioteca pra **"Quadro distrib. plástico - sobrepor"** (a "embutir" e a "Biblioteca BIM - Elétrica" vieram vazias; o padrão "Barramento Blindado/GIMI" é errado pra residência). Lista: "Barr. bif. - DIN - Cap. 12/16/24/28/34/36/48/56 disj. unip. - In Pente 63A/100A". projeto-teste: **Cap. 12 disj. unip. - In Pente 63A** (bifásico), Posição Média.
- Ajuste fino depois: **Desenhos/Elementos › Mover** (Selecione → Ponto de referência → Outro ponto).
- **Local no projeto-teste (projetista):** parede de baixo da cozinha, junto à porta do quarto (perto dos interruptores b/c e da geladeira), não na parede do WC que eu tinha escolhido. Centro geométrico da casa, a meio caminho de todos os cômodos.
- Se aparecer "O ponto informado encontra-se em uma ordenada diferente da atual. Deseja mudar a ordenada atual para 0?" → **Não** (o clique pegou a cota 0 da arquitetura; a altura deve ser a da Rede).
- [teste] Com "Ponto paralelo" ligado o QD pediu "Linha - Ponto inicial"; confirmar se é o modo pela parede.

## Criar circuitos: fluxo confirmado no projeto-teste (06/12/2026)
1. Operações › **Gerenciador** → Pavimento › Elétrica › **QD1** → botão direito → **Adiciona circuito** → abre "Propriedades dos circuitos".
2. Na janela, **+** cria o próximo circuito; **clicar o número na lista à esquerda** pra editar (o + não seleciona o novo; sem isso a Descrição vai pro circuito errado). Conferir a Descrição de cada um no fim.
3. Campos usados: **Descrição**; **Tipo** = categoria do fator de demanda: "Iluminação e TUG's (Casas e apartamentos)" pra ilum./TUG; "Chuveiros, ferros elétricos, aquecedores" pro chuveiro; "Condicionador de ar tipo janela" pro ar (não tem split); "Uso Específico" pro resto. **Alimentador › Esquema**: F+N = 127 V, **F+F = 220 V**. A Fase é distribuída automaticamente.
4. Truque: arrastar o divisor das colunas pra esquerda pra ler os nomes longos. As listas abrem roladas: conferir o item antes de clicar.
5. OK. Depois, botão direito no circuito → **Definir circuito** → clicar os pontos (F2 pra afastar) → Enter.
6. Iluminação: selecionar só as lâmpadas; o Builder pergunta "O comando X não pertence ao circuito N. Deseja associar?" pra cada comando → **Sim** (leva os interruptores junto).
- projeto-teste: 1 Iluminação | 2 TUG Sala e Quarto | 3 TUG Cozinha | 4 TUG WC | 5 Chuveiro (F+F) | 6 Ar (F+F) | 7 Cooktop (F+F) | 8 Microondas | 9 Geladeira.
- **Tomadas em conjunto com interruptor** (TUG): selecionar o conjunto; o Builder pergunta "O comando X não pertence ao circuito N…" → **Não** (a tomada vai pro circuito de TUG e o comando da luz fica no de iluminação).
- **Caixas coladas** (ex.: Mic + 2x): janela de seleção pega as duas. Dar Zoom (F5) bem perto e **clicar direto dentro da caixa** desejada (1 sel).
- Os números do circuito aparecem ao lado de cada ponto na planta: conferir no fim que nenhum ponto ficou sem número.
- O DR do WC e as seções ficam pro processamento (o campo "Proteção IDR/Utilização" não abriu na criação).

## Condutos: estudo de 07/12/2026 (artigos AltoQi + boas práticas)
**Engenharia (boas práticas):**
- Sai um eletroduto do QD pra **caixa de luz no teto** de cada cômodo (laje); da caixa de luz **desce** pro interruptor e pras tomadas do cômodo; as tomadas do cômodo podem ser interligadas entre si (UFRJ/Procobre, regra E: "ligar interruptores e tomadas ao ponto de luz de cada cômodo"; Engehall: https://engehall.com.br/como-distribuir-eletrodutos/).
- **Interruptor nunca direto do QD**: o eletroduto vem da caixa de luz do teto.
- Cargas grandes (chuveiro, ar, cooktop) em eletroduto próprio direto do QD (prática; cozinha em duto exclusivo — Engehall).
- Caixa onde o condutor entra/sai/muda de direção; ≤15 m entre caixas, −3 m por curva de 90°, ≤3 curvas (NBR 5410 6.2.11, via Engehall; conferir leitura na norma). Ocupação 40% (3+ condutores). Mínimo prático ø3/4".
- Diagonal na laje: aceitável (encurtar distâncias). Na parede: descida vertical (prática de obra, sem fonte formal).
**Builder:**
- Config do automático: **Arquivo › Configurações › Fiação › Preferências › Operações**: Peso A (4), Peso B (2), nº de condutos por caixa por posição, **"Ligar diretamente ao quadro pontos com potência maior que X W"**, comprimento máximo (15 m).
- Automático não liga: quadros entre si, outro pavimento, posição Teto↔Piso, > comprimento máx., pontos sem circuito/sem quadro, ligações em "T". Interruptor liga às cargas do seu comando.
- Manual: Lançamento › Conduto (Início → Fim, captura ligada); "Conduto reto"; **"Conduto multi curva"** pra escolher o caminho por vértices; Esc encerra.
- Editar: selecionar + Delete; Lançamento › Conexão › **Reposicionar conexões**; conexão solta ("Não existe tubo ligado a esta conexão") → apagar o circulinho ou ligar um conduto.
- Fixar caminho da fiação: Gerenciador › Propriedades do circuito › "Fixar fiação lançada" = Sim.
- Fontes: 360000824314, 115001767053, 115001820153, 115004990553, 10572253134103, 360043651813, 360001658113, 360000215513.

## Jeito do projetista de corrigir condutos (gravado 07/12/2026)
- **Não apaga tudo e relança.** Roda o automático e corrige **trecho a trecho**:
  1. **Apagar** (comando, "Apagar - Selecione") clicando **um conduto por vez** (1 sel) → Enter.
  2. **Conduto** manual: "Conduto - Início" (caixa de origem, ex.: lâmpada do teto) → "Conduto - Fim" (ponto de destino) → Esc.
  3. **Deslocar** ("Ponto de deslocamento"/"Deslocamento") pra afastar condutos sobrepostos.
- Liga interruptor e tomadas a partir da caixa de luz do cômodo; cargas grandes direto do QD.
- **Comando Conduto = ícone grande "PVC ø3/4" (COND)"** (parte de cima; a seta embaixo escolhe a bitola). Os botões pequenos ao lado são **modos**: "Conduto reto (RT)" e "Conduto multi curva (MC)", e não abrem comando.
- Fim do conduto: clicar **dentro da caixa** do ponto (dar Zoom F5 antes). Se aparecer "A conexão adicionada não se apoia em nenhuma conexão… Confirma?" → **Não** e clicar de novo mais preciso. "Condutos com posições de início e fim idênticas" = o conduto já existe.
- Ponto lançado depois dos circuitos fica **vermelho** (circuito indefinido): Gerenciador › circuito › Definir circuito.
- **Apagar conduto sem levar o ponto:** digitar **APAGAR** na caixa de comando da barra de status + Enter ("Apagar - Selecione"), dar zoom alto e clicar **exatamente na linha ciano** (medir a posição com zoom de tela; 3 px fora = 0 sel) → Enter. Clique simples sem comando costuma pegar o texto de potência (ex.: "1630W") — é só rótulo descritivo, volta ao processar.
- Selecionar só condutos: clicar em cima da linha ciano (não usar janela, que pega os pontos).

## Passar cabos / condutos (depois dos circuitos, antes de processar)
- **Lançamento › Distribuir condutos** (peça do conduto no grupo Conduto, ex.: PVC ø3/4"). Liga ao QD todos os pontos que já têm circuito definido (artigo 360000824314).
- Não liga: ponto sem circuito, circuito sem quadro, QD em outro pavimento, ponto a mais de 15 m (padrão); não liga Teto com Piso nem um quadro a outro.
- Conferir no fim: ponto sem linha de conduto = sem circuito ou longe demais. Ajuste manual: Conduto (grupo Conduto) entre dois pontos.
- projeto-teste (06/12/2026): rodou de primeira; criou também as descidas do teto pra parede (triângulos amarelos).

## Entrada de serviço, medição e hierarquia (ANTES de processar)
Ordem: **Entrada de serviço (AL1) → Quadro de medição → QD(s)**. Sem isso o curto presumido = 0 e todos os circuitos dão ERRO. (Esqueci isso no projeto-teste; o projetista cobrou.)
1. Entrada de serviço (art. 360002485913): Lançamento › Rede (Posição) › Quadro (Esquema) › **Entrada de serviço** → ponto de inserção → Peça: concessionária (ex.: "Entrada de serviço - CELESC") → ponto diretor → Enter.
2. Propriedades do AL1 (Gerenciador): Esquema, Tensão (220/127), Fases, Potência presumida (trafo da rede), Tipo "Unidade consumidora individual".
3. Quadro de medição: Lançamento › Quadro de distribuição (seta) › **Quadro de medição**; peça da concessionária.
4. **Salvar edificação** e depois Lançamento › Quadro › **Associar quadros**: arrastar pra montar AL1 > medição > QD1 (art. 115010386668). Cria o disjuntor geral no superior.
5. Conduto entre entrada/medição/QD: lançar manual (Conduto).
6. Processar de novo.

## Processar (projeto-teste, 07/12/2026)
- Operações › **Processar** → "O projeto Fiação" + marcar **Passar fiação, Balancear fases, Dimensionar circuitos, Salvar após o processamento** → OK.
- Conferir: Gerenciador › botão direito no QD › **Gerar planilhas › Quadro de cargas** (abre no Excel; o arquivo fica em `...\Documentos\Projetos\<obra>\Arquivos do projeto\Documentos\Fiação\<pavimento>\Quadro de cargas (QD1).xlsx`).
- **Status ERRO em todos** = "Não foi possível definir a capacidade de interrupção por curto-circuito": curto presumido = 0 porque **falta a Entrada de serviço/alimentador predial** (art. 115003148694). Lançar a entrada de serviço e ligar ao QD, depois processar de novo.
- Ver o Status: Gerenciador › circuito › Propriedades › rolar até o fim (alargar a coluna pra ler).
- MCP de leitura (list_circuitos) falhou por credencial do Google Drive; ler pela planilha.

## Criar e definir circuitos [confirmado]
1. Abrir o **Gerenciador**: `Operações › grupo Exibir`.
2. Adicionar um **circuito** ao **quadro de distribuição**.
3. Escolher um **esquema** compatível com a peça (ex.: tomada).
4. Usar **Definir Circuito** para associar os pontos ao circuito.
5. QD em outro pavimento: usar **Definir circuito** ou alterar o pavimento nas propriedades do ponto.

## Método de instalação [confirmado]
- Definido nas **propriedades do circuito ou do quadro**, pelo Gerenciador.

## Processar e ler resultados [confirmado]
1. **Processar** com "Dimensionar circuitos" habilitado (ver `builder-analisar-projeto`).
2. Resultados no **quadro de cargas** + **relatório de dimensionamento de circuitos**.

## Conferência por MCP (esta é a única verificação automática disponível) [confirmado]
- `list_qd` — lista todos os quadros do projeto aberto.
- `get_qd` (quadro) — dados de um QD específico (CSV).
- `list_circuitos` — lista todos os circuitos.
- `get_circuitos` (circuito) — dados de um circuito específico (XLSX).
- Fluxo sugerido: processar no Builder → `list_qd` → `get_qd` do quadro → `list_circuitos` → cruzar com o que foi lançado.

## A confirmar no teste
- Nomes/menus exatos na versão instalada.
- Comando de console (ex.: **AUTOLANC** para condutos) — citado no Guia de Comandos AltoQi, **não confirmado em artigo**.

## Fontes AltoQi
- Criar e definir circuitos e comandos: https://suporte.altoqi.com.br/hc/pt-br/articles/115009507467
- Esquema de ligação: https://suporte.altoqi.com.br/hc/pt-br/articles/115010057568
- Parâmetros de dimensionamento: https://suporte.altoqi.com.br/hc/pt-br/articles/115002210193
- Relatório de dimensionamento de circuito: https://suporte.altoqi.com.br/hc/pt-br/articles/360009610693

### Onde ficam os botões (Builder 2026, testado 07/12/2026)
- Grupo **Quadro** da guia Lançamento, ícones pequenos à esquerda do "Quadro de distribuição": 1º = Transformador, **2º = Entrada de serviço**, 3º = Gerador de energia.
- Coluna de ícones à direita do Inversor: o do meio = Copia elementos; **o de baixo = Associar quadros** (abre o painel "ASSOCIAR QUADROS").
- Quadro de medição: seta do botão "Quadro de distribuição" › Quadro de medição (o botão passa a mostrar "Quadro de medição").
- Peças padrão que vieram: Entrada de serviço **concessionária** (ramal subterrâneo) e medição **AMPLA** (unidade consumidora individual). Trocar pela concessionária da obra.
- **Associar arrastando:** o arraste rápido não pega. Segurar no **ícone** do quadro, mover devagar em vários passos, parar 1 s sobre o quadro de destino e soltar. Montado AL1 > QM1 > QD1.
- **Conduto entre quadros:** dar Zoom (F5) até ver os triângulos vermelhos de conexão; comando Conduto, clicar triângulo de um e triângulo do outro. Em zoom baixo o clique não pega.
- **Antes de lançar a entrada:** confirmar com o projetista qual lado é a rua. No projeto-teste eu supus o lado de cima e era o Quintal.
- **Posição (projetista, projeto-teste 07/12/2026):** entrada de serviço (AL1) **um pouco à frente do muro**, do lado da rua; quadro de medição **no muro da frente**. Ponto diretor da entrada pra rua, assim a conexão (triângulo vermelho) fica virada pro muro; diretor da medição pra dentro do lote.
- Apagar quadro desfaz a associação: depois de relançar, refazer o Associar quadros.
- Conduto QM1 → QD1: começar no triângulo da medição, aproximar o QD com a rodinha do mouse (centra no cursor) e Alt+F7 (Enquadrar por tecla, não digita comando). Ao clicar no QD o Builder pergunta se muda a ordenada pra altura do quadro (132,6): **Sim**.
- Gerar planilha falha ("Erro abrindo arquivo") se o .xlsx anterior estiver aberto no Excel: fechar o Excel antes.

## Verificar quadros e circuitos sem planilha (projetista gravado, 07/12/2026)
Mais rápido que gerar o quadro de cargas, e não depende do Excel.
- **Quadros:** Gerenciador › botão direito em AL1/QM1/QD1 › **Propriedades**. Abre "Propriedades dos elementos" com **todos os quadros na lista da esquerda** (QD1, QM1, AL1); clicar em cada um e rolar. Conferir:
  - AL1 (entrada): Alimentador 2F+N, 220/127 V, fases R+S; Fornecimento de energia › Potência presumida (kVA) e Icc; Tipo de instalação = "Unidade consumidora individual".
  - QM1/QD1: Alimentador (quadro de origem), fiação (cabo, seção), Proteção (disjuntor), DPS, Dimensionamento › Entrada de serviço (concessionária, disjuntor mínimo, condutor mínimo, categoria de fornecimento), corrente de projeto/cabo, Icc, queda de tensão parcial/total e **Status**.
- **Circuitos:** Gerenciador › botão direito num circuito (ex.: "1 - Iluminacao") › **Propriedades**. Abre "Propriedades dos circuitos" com os 9 circuitos na lista; por circuito: esquema, fases, potências por fase, Ip, Ip' (fatores), Iz, seção calculada/necessária, Icc, disjuntor calculado, queda de tensão e **Status**.
- **Condutos:** selecionar o conduto na planta abre o painel **Dimensionamento** (direita): peça atual, grupos e peças disponíveis, taxa de ocupação (máx. 40%) e comprimento. Trocar ali o grupo/diâmetro.
- projeto-teste: o projetista trocou o conduto AL1→QM1 (ramal de entrada subterrâneo) de "Eletroduto tipo leve 1"" para **"Eletroduto tipo pesado (PEAD) 1.1/4""** (ocupação 24,7%). Entrada enterrada = PEAD.
- Valores projeto-teste conferidos: AL1 15 kVA; QM1 cabo 25 mm², Ib 71,1 A, Iz 89 A, disjuntor 80 A, Icc 6 kA, ΔV 0,07%; entrada concessionária B3 (disjuntor mín. 70 A, condutor mín. 16 mm²); QD1 a 9,23 m, ΔV total 0,81%; todos Status Ok.

## DR num circuito (testado 07/12/2026)
- Gerenciador › botão direito no circuito › Propriedades › seção **Proteção › Grupo** → escolher o disjuntor DR pelo esquema do circuito:
  - F+N (127 V): "Disjuntor bipolar DR (fase/neutro - In 30mA) - DIN".
  - F+F (220 V): "Disjuntor bipolar DR (fase/fase - In 30mA) - DIN".
  - Há tetrapolares DR (2F+N / 3F+N) para circuitos trifásicos.
- "Proteção IDR › Esquema" só oferece "Dispensar" no circuito; o DR entra pelo **Grupo do disjuntor**, não pelo IDR.
- Depois: OK, Processar (dimensionar circuitos) e conferir Status nas Propriedades.
- projeto-teste: WC (4) e Chuveiro (5) com DR 30 mA; Status Ok (chuveiro 40 A / 6 mm², WC 10 A / 2,5 mm²).

## Quadro vermelho na planta: peça com poucos disjuntores (projetista gravado, 08/12/2026)
- Sintoma: o símbolo do QD fica **vermelho** e, ao passar o mouse, aparece "Quadro com mais circuitos do que o cadastrado na peça". O **Status das Propriedades continua Ok**, então só a planta mostra o erro. Olhar a planta, não só o Status.
- Correção: selecionar o QD na planta, painel Propriedades › filtro "Conexão elétrica" › **Peça**. Trocar Grupo/Peça por uma caixa com capacidade ≥ circuitos + reservas. projeto-teste: 9 circuitos → "Quadro distrib. chapa pintada - sobrepor / Barr. bif. no Fuse+disj. geral - UL / Cap. 20 disj. unip. - In barr. 100 A".
- Depois: Processar com "Dimensionar circuitos" e salvar. Conferir o Status nas Propriedades.
- Os disjuntores vermelhos no desenho do quadro são a cor normal do símbolo. Para saber se ainda há erro, passar o mouse: se nenhum aviso aparece, está ok (projetista confirmou em 08/12/2026).

## DPS no quadro (testado 08/12/2026)
- Gerenciador › botão direito no QD › Propriedades › Proteção › **DPS**:
  - Classe: "Dispositivo de Proteção".
  - Grupo: "Dispositivo de proteção contra surto - UL".
  - A peça é escolhida pelo Builder.
- Quantidade 3 com "Proteger barramento neutro = Sim" (2F+N).
- Depois: OK, Processar com "Dimensionar circuitos" e conferir o Status.
- projeto-teste: QD1 com DPS de 175 V e 8 kA, Status Ok, ΔV total 0,75%.

## Limpeza da planta e pranchas
Movido para `builder-limpar-dwg` (limpeza) e `builder-pranchas-entrega` (pranchas, margem, carimbo).

## Forçar seção de um circuito (testado 11/12/2026)
- Gerenciador › QD1 › botão direito no circuito › Propriedades › Fiação: **Fixar = Sim** libera "Seção (mm²)"; escolher. Com fase ≤ 16 mm², terra igual à fase: **Fixar terra = Sim** e mesma seção.
- Processar (Operações) com "Passar fiação" + "Dimensionar circuitos"; sem "Balancear fases" para não mexer nas fases.
- projeto-teste: Ar condicionado (6) fixado em 4 mm² + terra 4 mm² por segurança (pedido do projetista); resultado Iz 32 A, disjuntor 10 A, ΔV 0,88%, Status Ok. Os 9 circuitos Ok.
