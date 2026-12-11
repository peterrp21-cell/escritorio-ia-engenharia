---
name: builder-limpar-dwg
description: Use para limpar e preparar a planta de arquitetura DWG antes ou depois de importar no AltoQi Builder, removendo o que não é referência e evitando ruído no croqui de instalações.
---

# Limpar/preparar DWG no AltoQi Builder

Limpeza da arquitetura para deixar só o que serve de referência ao lançamento. Marca **[confirmado]** x **[a confirmar no teste]**.

## No CAD, antes de importar [confirmado]
1. Manter só paredes, portas, janelas e o que for referência de lançamento.
2. Apagar móveis, vegetação, hachuras, texturas e textos não usados.
3. Rodar **PURGE** para remover blocos/camadas/estilos sem uso.
4. Aproximar a planta da origem (0,0); não mover só o UCS.

## Depois de importar, dentro do Builder [confirmado]
1. Esconder elementos da arquitetura que atrapalham o croqui (não precisa apagar a referência externa).
   - Artigo: "Como fazer para não visualizar alguns elementos da arquitetura no croqui".
2. Manter **desabilitadas as referências externas** das outras disciplinas enquanto executa comandos.

## Limpar a planta elétrica depois da fiação (projetista mostrou, 07/12/2026)
- **Otimizar indicações:** guia Operações › grupo **Otimizações** › **Otimizar indicações** (fim do ribbon, rolar à direita). Reposiciona os textos de fiação/condutos (barra "Otimizando indicações - Fiação"). Rodar depois de passar fiação. As opções ficam em Arquivo › Configurações › Fiação › Preferências › Operações (já vêm "Sim", posicionar texto "Conduto e linha de chamada").
- Depois do otimizar, dar zoom e **mover à mão** as indicações que ainda encavalam (selecionar o texto, fica amarelo, arrastar).
- **Plantas separadas de luz e força** (sugestão AltoQi pra planta poluída): Arquivo › Configurações › Fiação › Preferências › **Exibição** › Plantas adicionais: "Pontos elétricos (luz)" e "(força)" = Sim; depois passar a fiação. Artigo "Gerando plantas adicionais de luz e força".
- Fonte: https://suporte.altoqi.com.br/hc/pt-br/articles/115004358613
- **Textos e símbolos elétricos do arquiteto (resolvido 08/12/2026):**
  - Símbolos do arquiteto (amarelo = nível 2, verde = nível 3): com o croqui **Fiação** ativo (conferir o título "PAVIMENTO - FIAÇÃO" na janela), Desenhos › Níveis › desmarcar **Exibir** nos níveis 2 e 3. Só some na Fiação.
  - **Cuidado:** se a janela ativa for o croqui da arquitetura ("Arquitetura"), o mesmo diálogo mexe nos níveis da própria arquitetura e esconde em todos os croquis, inclusive no hidráulico. Erro que cometi e desfiz.
  - Textos do arquiteto ("2 TECLAS - 1 THREE-WAY", "127V/220V") ficam no nível 0, junto com as paredes, e não dá pra separar por nível. Abrir o croqui da arquitetura (Edificação › clique direito › Abrir), clicar em cada texto (somam na seleção) e apertar Delete. Nomes de ambiente ficam.
  - "CHU 7500W", "ARC18000", "FOG5 3300W", "GEL 140W" e "1000W" são rótulos do Builder (potência das peças), não do arquiteto.
  - Cópias soltas da planta no meio do croqui são da arquitetura (não selecionáveis na Fiação). Deixar fora das regiões de impressão em vez de apagar.
  - Fonte: https://suporte.altoqi.com.br/hc/pt-br/articles/115002779893
- **O projetista mostrou (08/12/2026, 2ª vez):** para a planta final ficar limpa, ele **apaga** os símbolos elétricos do arquiteto direto no croqui da arquitetura: zoom no ambiente, clicar no símbolo (Ch, setas "2x", círculos verdes, triângulos), Delete. Um a um, ambiente por ambiente. Esconder os níveis só na Fiação não basta para ele; apagar na base é o padrão.
- **Atalho que funcionou (08/12/2026):** Níveis › desmarcar **Capturar** do 0 e PORTAS (paredes ficam travadas), janela + Delete pega parte dos símbolos; o resto vai por clique um a um (soma na seleção) com zoom. Religar Capturar no fim.
  - Clicar num texto colado em linha da bancada pega a linha junto (fica amarela). Shift/Ctrl+clique não tira da seleção: Esc e refazer. Texto colado em linha: F5 zoom bem perto e janela da esquerda pra direita só em volta do texto.
  - Legenda de símbolos do arquiteto fora do lote: a janela pegou o contorno do lote junto. Deixar fora da região de impressão.
- Sobras de cópias da planta DWG soltas no croqui: apagar antes de gerar a região de impressão.

## A confirmar no teste
- Até onde dá para limpar dentro do Builder x precisar voltar ao CAD.
- Efeito da importação simplificada (malha 2D) sobre a limpeza.

## Fontes AltoQi
- Preparar arquitetura (limpeza + PURGE): https://suporte.altoqi.com.br/hc/pt-br/articles/115001514893
- Não visualizar elementos da arquitetura: https://suporte.altoqi.com.br/hc/pt-br/articles/115002779893
- Dicas de utilização do Builder: https://suporte.altoqi.com.br/hc/pt-br/articles/115004900674
