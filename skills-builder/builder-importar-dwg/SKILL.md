---
name: builder-importar-dwg
description: Use ao importar uma planta de arquitetura em DWG no AltoQi Builder como base para projeto de instalações (hidráulico ou elétrico). Cobre preparação do DWG, comando de importação e tratamento como referência externa.
---

# Importar DWG no AltoQi Builder

Passo a passo para trazer uma planta de arquitetura (.dwg) como base. Cada passo marca se é **[confirmado]** (tem artigo AltoQi) ou **[a confirmar no teste]**.

## Antes de importar — preparar o DWG [confirmado]
1. Abrir o DWG no CAD e manter **só os elementos que servem de referência** para o lançamento.
2. Apagar móveis, vegetação, hachuras, texturas e textos que não serão usados.
3. Rodar **PURGE** para remover resíduos.
4. Deixar a planta o mais perto possível da **origem (0,0)**. Não mover apenas o UCS.
5. Usar **um arquivo .dwg por pavimento**.

## Importar [confirmado em teste 23/11/2026]
1. **ARQUIVO › Importar...** (o menu ARQUIVO é custom: abrir com clique e navegar; no Builder 2026 o item Importar fica logo abaixo de Salvar).
2. No diálogo "Importar arquivo" (filtro já em *.dwg), digitar o caminho completo no campo **Nome** e clicar **Abrir**. Ex. testado: `D:\\Projetos\\Obra\\arquitetura.dwg`.
3. O DWG abre como uma **aba de desenho** (ex.: "Arquitetura") com a prancha/carimbo e os layouts do arquiteto.
4. Conferir **escala e posição da origem**; se a planta vier com carimbo + vários layouts, limpar/isolar a planta de referência (ver `builder-limpar-dwg`).

## Importante: referência do croqui x desenho avulso [confirmado em teste 23/11/2026]
- **ARQUIVO › Importar...** traz o DWG como **desenho avulso** (aba própria), que NÃO aparece como fundo dos croquis de disciplina. O croqui fica preto.
- Para a arquitetura virar **referência do croqui** da disciplina: botão direito na disciplina na árvore (ex.: Hidráulico) → **Importar › Desenho** → digitar o caminho do .dwg (filtro vem *.cad; digitar o caminho completo abre o .dwg assim mesmo) → Abrir. O Builder salva como croqui **Arquitetônico** e passa a aparecer como "Arquitetura" sob a disciplina, servindo de fundo.
- Depois, **enquadrar** (os botões de lupa da barra de status são zoom-janela; dar zoom na região do desenho). A planta pode vir com carimbo + plantas duplicadas → isolar uma planta limpa (ver `builder-limpar-dwg`).

## ESSENCIAL antes de lançar: escala e origem da arquitetura [confirmado em teste 23/11/2026]
Sem isso as peças saem com tamanho/posição errados. Fazer **escala primeiro, depois origem**, no desenho importado.

**Jeito do projetista (gravado na tela em 29/11/2026, ~60 s, deu 15,0 cm de primeira):**
1. Escala da barra de baixo em **1:50**.
2. Enquadrar, selecionar tudo com janela (barra: "Selecione (229 sel)").
3. **Posicionar origem** (PO) com o desenho selecionado → "Ponto de referência" → um clique. (Fez a origem ANTES da escala.)
4. **Converter escala** → seleção → Enter → "Ponto de referência": deu zoom no **Quarto** e clicou um ponto ali.
5. "1º ponto" / "2º ponto": **zoom muito alto**, a ponto de a parede ocupar boa parte da tela (as duas faces bem separadas). Clicou as faces de uma parede vertical, na horizontal.
6. "Distância" = **15** → Enter → "Escalar textos?" → **Sim**.
7. Conferiu com o **Medir**: "@ 0.0 x -15.0" (reta, 15 cm).
- **Não mexeu na captura** (padrão). Com zoom alto o padrão funciona. O meu erro foi clicar os pontos com zoom baixo.

**1. Converter escala (CONVE)** — fonte art. 115002400873 / 115002543994, fluxo confirmado pelo projetista em 29/11/2026:
1. Duplo clique no desenho importado (ex.: "Arquitetura") na janela Edificação.
2. **Antes de tudo:** na barra de status (embaixo), setar a **escala** no combo (ex.: **1:100**). Abrir a lista e rolar; não digitar na caixa.
3. **ANTES de clicar pontos, ajustar a captura** (engrenagem "Opções da captura personalizada" na barra de status, ao lado do ímã): deixar **só Perpendicular e Ponto próximo** ligados; desligar Extremidade, Médio, Centro, Quadrante, Rastrear referência e Rastrear extensão. Com o padrão (Extremidade/Médio ligados) o clique pula pra ponta/meio da linha e a medida sai na diagonal (2 CONVE errados no teste de 29/11). **Restaurar o padrão no fim.** (Obs.: o artigo fala em desligar ponto próximo; na prática, pra pegar face de parede, ponto próximo LIGADO foi o que funcionou.)
4. Guia **Desenhos › grupo Manipular › Converter para escala** (botão pequeno, atalho CONVE). Barra: "Converter escala - Selecione".
5. Selecionar **o desenho inteiro**: Enquadrar (botão na barra de status) e fazer janela com **dois cliques** (um canto, depois o outro). Barra mostra "(N sel)". **Enter**.
6. "Ponto de referência" → clicar um canto da planta.
7. "1º ponto" / "2º ponto" → dar **muito zoom** (a parede precisa ocupar dezenas de pixels; dá pra rolar o zoom no meio do comando) e clicar as **duas faces da parede**, no mesmo alinhamento, longe de pontas e de outras linhas. Em zoom baixo as linhas ficam coladas e o clique cai na linha errada (deu 9,99 e 20,6 no teste). A face interna pode ter **linha dupla** (reboco), e qual delas é a face muda de parede pra parede: medir antes com o Medir no mesmo zoom.
8. "Distância" → digitar a medida real em **cm** (projeto-teste: parede = **15**) → Enter.
9. "Deseja escalar os textos selecionados também?" → **Sim**.
10. **Conferir com Medir contorno** (Desenhos › Ferramentas): a medida tem que sair **reta** (dx=0 ou dy=0). Diagonal = snap errado; desfazer e refazer.
- Diagnóstico de unidade: no projeto-teste o DWG veio em **metros** (parede = 0,15 no Medir) → fator ×100.
- **Ctrl+A no Builder abre "Abrir arquivo"**, não seleciona tudo.

**2. Posicionar origem** — fonte art. 115002445194 / 115002116173:
1. No mesmo desenho importado, guia **Desenhos › grupo Ferramentas › Posicionar origem**.
2. Clicar num **ponto comum a todos os pavimentos** (canto extremo, escada, elevador).
3. Se a arquitetura sumir, **Enquadrar** e salvar. Repetir para cada arquitetura importada.
- Se já começou a lançar e precisa mudar: ajustar primeiro nos croquis de projeto, depois na arquitetura.
- DWG com coordenadas muito altas: mover pra perto de (0,0) no CAD antes de importar (mover só o UCS não resolve).

## Nota de automação (controle de tela)
- Mouse só acerta com o script **DPI-aware** (ver memória controle-tela-powershell). O menu ARQUIVO não responde a hover sintético; usar clique direto/atalho.

## Opções [confirmado]
- Hachuras: ativar em `Configurações › Sistema › Preferências › Ferramentas › Importação DWG/DXF › Importar Hachuras = Sim`.
- Imagens só entram se estiverem como **OLE Object** no DWG.
- Arquivos grandes (atualização 2025-11): **importação simplificada** carrega o DWG como bloco único em malha 2D.

## A confirmar no teste
- Caminho exato dos menus na versão instalada.
- Se a limpeza será feita no CAD de origem ou dentro do Builder (ver `builder-limpar-dwg`).
- Como importar via **console** (não documentado em artigo).

## Fontes AltoQi
- Preparar arquitetura: https://suporte.altoqi.com.br/hc/pt-br/articles/115001514893
- Importar arquitetura no Builder: https://suporte.altoqi.com.br/hc/pt-br/articles/115002411354
- Referências externas: https://suporte.altoqi.com.br/hc/pt-br/articles/115001218353
- Criar edificação: https://suporte.altoqi.com.br/hc/pt-br/articles/115009879307
