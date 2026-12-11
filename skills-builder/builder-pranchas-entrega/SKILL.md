---
name: builder-pranchas-entrega
description: Use para montar as pranchas de entrega de um projeto no AltoQi Builder - organizar folhas como o projeto de referência, escolher formato, criar margem com o carimbo do escritório, preencher o carimbo e exportar.
---

# Pranchas de entrega no AltoQi Builder

## 1. Antes de gerar: planejar as folhas pelo exemplo [confirmado 08/12/2026]
Abrir os PDFs do projeto de referência e montar uma tabela folha × formato × conteúdo. A referência (Exemplos projetos/Projeto 01/ELE) organiza assim:
- E01 situação/implantação com a entrada de energia, legenda e carimbo;
- plantas elétricas grandes, ocupando a folha, com legenda e notas gerais numa coluna à direita e quadros de cargas embaixo;
- uma folha com os detalhes do padrão de entrada e da medição;
- uma folha com unifilar/multifilar, quadro de cargas, quadro de demanda e detalhes.
O formato acompanha o tamanho do desenho (a referência usa A0 porque a casa é grande). Uma casa pequena vai em A1/A2, com a planta a 1:25.
Erro já cometido: gerar a folha antes de planejar. A região pegou o lote inteiro, a casa ficou minúscula e faltaram notas e detalhes. Validar a tabela com o projetista antes.

## 2. Detalhes e legendas na planta [confirmado]
- Operações › Legenda de peças / condutos / fiação; Gerenciador › clique direito no quadro › Gerar detalhe na planta (quadro de cargas, demanda, unifilar/multifilar editável).
- Desenhos › Mover para organizar; se perguntar "ordenada diferente", responder Não.
- Layout do exemplo (folha 01, planta): a planta fica à esquerda. A coluna da direita leva, de cima para baixo, a legenda de condutos, a legenda das indicações, a legenda de símbolos e as NOTAS. Embaixo entram as legendas de fiação e um detalhe; o carimbo fica no canto inferior direito. A folha 05 (diagramas) leva o multifilar do QD, o quadro de cargas, o unifilar e QM, o quadro de demanda e o detalhe da medição no muro da concessionária.
- Inserir legenda: o botão pede "Ponto de referência", então clicar onde ela deve ficar. A geração demora uns 15 s (barra de progresso no canto inferior direito); esperar antes de mexer.
- projetista (gravado 08/12/2026) inseriu as tabelas em coluna, à direita do lote: legenda de condutos, legenda de fios (neutro, fases, terra, retorno), legenda de peças e lista de materiais. **Uma legenda que sai vazia é porque o projeto não tem aquele item**, e não é erro; apagar.
- **Legenda de fiação sai vazia** (só o título) quando a planta usa a indicação de fiação direto no conduto, como no projeto-teste. Nesse caso a fiação já está na planta: apagar a legenda vazia. (08/12/2026)
- O zoom pela roda tem limite. Com tabelas pequenas o texto vira barras e não dá para ler; conferir selecionando o objeto ou pela prancha.

## 2b. Escala da planta [confirmado 08/12/2026]
- A escala é do **croqui**, não da região nem da prancha: caixa de escala na barra de status (ex.: 1:50 → 1:25), com o croqui aberto.
- Textos e indicações mantêm o tamanho no papel. Só a geometria muda (na tela parecem encolher).
- Conferir o tamanho: passar o mouse em dois cantos da casa e ler as coordenadas na barra de status (em cm). Folha útil A1 ≈ 80 × 57 cm → 20 × 14 m a 1:25. projeto-teste: 6,7 × 6 m → 27 × 24 cm.
- Outra saída, só na folha: Pranchas › duplo clique no detalhamento › Alterar apenas na prancha › Escalar (artigo 115003141774).
- **F5 = zoom por área** só funciona com o comando livre. Com seleção ativa, os dois cliques viraram uma janela de seleção (65 itens). Esc duas vezes antes de qualquer zoom, e nunca apertar Delete depois de um F5 que não deu zoom.

## 3. Região de impressão e geração [confirmado]
- Operações › Região de impressão, uma por folha. Salvar.
- Elementos › Edificação › ícone Geração de pranchas › marcar só as regiões › aba Margem (OK só habilita depois de escolher a margem) › OK.
- A prancha abre por clique direito › Abrir (duplo clique não abre).

## 4. Margem com o carimbo do escritório [confirmado]
- O carimbo do DWG de referência está no Layout, e o Builder só importa o Model.
- Fluxo: ODA File Converter (DWG→DXF) → script ezdxf (`laboratorio-ia-engenharia/margens-builder/gerar_margens.py`) → ODA (DXF→DWG). O script copia só as linhas e os rótulos do carimbo, desenha a folha e o quadro (25/10 mm), limpa o xdata (evita "Invalid RegApp"), converte MTEXT em TEXT com largura 0.75 (o Builder não mostra MTEXT direito) e escala para **cm**.
- No Builder: Ctrl+N › Elementos › Inserir arquivo (filtro DWG) › posição 0,0 › F12 salvar .cad.
- Conferir a escala inserindo o `Selo A1 - Elétrico.cad` padrão (pasta Modelos da instalação do Builder (Modelo 6 - Elétrico)) no mesmo desenho.
- Carimbo preenchido: uma margem por folha (`gerar_margem_casa_ana.py`), com cada valor ~4,5 mm abaixo do rótulo e o nome em cima da linha de assinatura.
- Aplicar: Pranchas › clique direito na prancha › Inserir margem › Procurar. A margem nova substitui a antiga.
- Nunca levar dados do cliente do exemplo; só preencher o que o projetista informar.

## 5. Textos e tabelas externos (testado 08/12/2026)
- **Inserir arquivo multiplica o DWG inteiro pela escala do croqui** (×25 a 1:25). Gerar o DXF em cm de PAPEL: texto 0,2 = 2 mm, entrelinha 0,4 (`margens-builder/gerar_notas_casa_ana.py`).
- Padrão do projetista: **A1 em todas as folhas**, layout que faça sentido para o tamanho do projeto. Lista de materiais fica fora da E02 se não couber.
- Região E02 projeto-teste: (-30,-300) a (1985,1150), digitando os dois pontos.
- Margens por folha: `gerar_margem_casa_ana.py` gera uma margem por folha (E01, E02, E03) com o conteúdo de cada uma. O carimbo não tem campo de número de folha. No projeto-teste a entrega final usou só a E02.
- **Geração de pranchas (projetista mostrou 08/12/2026):** painel **Edificação** (não o Pranchas) › selecionar Fiação › ícone de folha com "+" (6º da barra, depois do X vermelho). Abre "Gerar pranchas" com a árvore Detalhamentos.
- **Para gerar de novo uma região que já virou prancha, primeiro excluir a prancha existente** (painel Pranchas › clique direito › Excluir). Sem isso, a região não marca na árvore (fica cinza/sem check).
- Margem feita por script (.cad) não tem "área útil definida": o Gerar pranchas recusa. Definir: Pranchas › duplo clique na margem › Elementos › Detalhamentos › **Definir área útil** (ícone do meio da coluna, status "Área útil - 1º ponto") › 2 pontos › fechar salvando (artigo 360012499793).
- Com margem de script, a prancha pode sair com a margem de um lado e o desenho do outro (Inserir margem e regerar não corrigem). Correção registrada em "Encaixar na folha: o jeito certo" (mover o bloco do desenho para dentro da margem). Depois: salvar (a aba pode manter o * mesmo após Ctrl+S; conferir).
- Caixas de região no Gerar pranchas demoram a redesenhar: clicar, esperar 3 s e conferir com zoom antes de clicar de novo.

## A confirmar
- Logo (vem como OLE no DWG e não é importado).
- Campos automáticos do Builder no selo (artigo 115004447154).
- (Exportar PDF/DWG: resolvido, ver "Exportar a entrega".)

## Fontes AltoQi
- Margem com selo: https://suporte.altoqi.com.br/hc/pt-br/articles/115004457854
- Selecionar margem: https://suporte.altoqi.com.br/hc/pt-br/articles/360012494553
- Campos do selo: https://suporte.altoqi.com.br/hc/pt-br/articles/115004447154
- Projeto não cabe na folha: https://suporte.altoqi.com.br/hc/pt-br/articles/115003141774

### Ajustar escala do desenho na prancha (testado 11/12/2026, sem sucesso)
- Na prancha, o desenho gerado é 1 bloco (seleção por janela dá "1 sel"); a margem fica de fora.
- Escalar (Desenhos › Manipular, ícone "Escalar (SC)", ou botão direito › Escalar) aceita ponto e fator, mas NÃO muda o bloco. Fator decimal precisa de ponto ("0.8333"); vírgula dá "Informação inválida".
- Botão direito na região (Edificação › Regiões de impressão › P3) só oferece Abrir.
- O menu do bloco tem "Editar em prancha" e "Abrir original" (não testados). Escala provavelmente se define na Geração de pranchas (aba Visualização) — confirmar com o projetista.

### Encaixar na folha: o jeito certo (projetista gravado, 11/12/2026)
- O arranjo se faz no **croqui** (Pavimento - Fiação), não na prancha: mover legendas, notas, unifilar e quadro de cargas para dentro do retângulo vermelho da região, e ajustar a região ao formato A1. projeto-teste: tudo coube numa única região (P3), A1, 1:25.
- Depois: excluir a prancha antiga, Gerar pranchas com P3 + "Margem A1 - projeto-teste E02".
- A prancha sai com a margem à esquerda e o desenho ao lado. Corrigir na prancha: janela da esquerda p/ direita só em volta do desenho ("1 sel") › Mover › ponto base em área vazia › destino deslocado até cair dentro da margem (projeto-teste: ~566 px à esquerda na tela). Conferir o carimbo livre.
- Escalar na prancha não altera o bloco (não usar).

## Exportar a entrega (testado 11/12/2026)
- **DWG:** Pranchas › botão direito na prancha › Exportar... › Formato "Arquivos DWG AutoCAD 2018 (*.dwg)". O destino é fixo na pasta do projeto do Builder (`Documentos\Projetos\<obra>\Arquivos do projeto\Desenhos`); o campo de caminho não aceita digitação. Se a prancha tiver alteração, ele pergunta se salva: **Sim** (é o jeito de tirar o * da aba, que o Ctrl+S não tira).
- **PDF:** botão direito › Imprimir... › Impressora "Salvar como PDF" › aba Página: margens 0/0/0/0 para a folha sair exatamente A1 841 × 594 (com 20 mm ela sai 881 × 634 e avisa "desenho excedeu as margens"). OK.
- Depois copiar os dois arquivos para a pasta de entrega do cliente (projeto-teste: `<pasta da obra>\\Entrega`).
- Conferir o PDF renderizando (PyMuPDF): página 841 × 594 mm e conteúdo dentro da margem.

## Carimbo gerado por script: o que revisar antes de exportar
- A margem vira 1 bloco no Builder; para editar texto teria de explodir (risco de perder a área útil). Melhor corrigir no script `margens-builder/gerar_margem_casa_ana.py`, regerar DXF › DWG › .cad e redefinir a área útil.
- projeto-teste: o carimbo não tem campo de número de folha; só o CONTEÚDO estava errado ("PLANTA BAIXA, LEGENDAS E NOTAS", do plano antigo de 3 folhas). Corrigido em 11/12 para "PLANTA, UNIFILAR E QUADRO DE CARGAS".
- O campo CONTEÚDO cabe ~35 caracteres (altura 0.2, fator 0.75). Texto maior é cortado na borda: confira renderizando o canto do PDF.
- Trocar o carimbo na margem já cadastrada: editar o DXF (ezdxf), regerar DWG (ODA), abrir a margem no Builder, apagar o bloco antigo (a área útil pontilhada fica), Elementos › Inserir arquivo com o DWG novo em 0,0, salvar. Depois excluir a prancha, gerar de novo, mover o desenho e reexportar (a prancha não atualiza sozinha).

## Lista de materiais em Excel (testado 11/12/2026)
- Edificação › clique direito em Fiação › Relatórios › Lista de materiais › Todas as redes. Os submenus só abrem pelo **teclado**: clique direito, depois Up, Up (Relatórios), Right, Up (Lista de materiais), Right, Enter.
- O Builder abre o relatório numa aba e salva um HTML em `...\Arquivos do projeto\Documentos\Fiação\<pavimento>\Lista de Materiais (Fiação).html` (cp1252). Não há botão de Excel.
- Converter com `margens-builder/lista_materiais_xlsx.py <html> <xlsx>` (bs4 + openpyxl). Atenção: a quantidade usa **ponto decimal** ("36.95 m"); não remover o ponto.
- O botão "Lista de materiais" da ribbon (Operações › Tabelas) insere a tabela no desenho, não exporta.
