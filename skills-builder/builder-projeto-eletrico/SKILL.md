---
name: builder-projeto-eletrico
description: Use para conduzir um projeto elétrico residencial completo no AltoQi Builder, do DWG do arquiteto até a entrega (PDF, DWG e lista de materiais em Excel). É o harness - dá as fases em ordem, os portões onde o projetista decide, o critério de pronto de cada fase e qual skill builder-* operar. Acionar com "projeto elétrico da obra X", "começa a elétrica", "faz o elétrico do zero", "retoma o elétrico".
---

# Harness · Projeto elétrico no AltoQi Builder

Fluxo testado de ponta a ponta no projeto-teste (29/11 a 11/12/2026). Cada fase só termina quando o **critério de pronto** for conferido na tela ou em arquivo. Nada de dar como pronto sem olhar.

## Regras fixas
- **Uma fase por vez, um portão por vez.** Nos portões (🔒), propor com justificativa e esperar o ok do projetista. Decisão de projeto é dele.
- **Estado da obra em arquivo:** criar/atualizar `<pasta da obra>\ESTADO-ELETRICO.md` a partir de `modelo-estado.md` (nesta pasta) ao fim de cada fase. Retomar sempre lendo esse arquivo.
- **Lançar 1, conferir, depois o lote.** Salvar a edificação ao fim de cada fase.
- **Operação:** computer-use com full control no "AltoQi Builder". Lições de tela em `builder-processo-geral`. Submenus: teclado. Cliques de precisão: zoom alto.
- **Discrição:** dados do cliente só os que o projetista informar; nada de dados de exemplos.
- Ao fim de cada sessão: entrada no DIARIO.md e melhoria na skill do tema (regra: sempre aprimorar as skills).

## Fase 0 · Briefing 🔒
Levantar e registrar no ESTADO: obra, cliente, endereço, concessionária, tensão (127/220, bifásico?), lado da rua, potências dos equipamentos (chuveiro, ar, fogão/cooktop, micro-ondas), potência das lâmpadas, formato e escala das folhas, pasta de entrega, carimbo (responsável, CREA, data, revisão).
**Pronto:** todas as linhas do bloco "Briefing" do ESTADO preenchidas ou marcadas "a definir".

## Fase 1 · Arquitetura no croqui → `builder-importar-dwg`, `builder-limpar-dwg`
Importar o DWG como referência da disciplina Fiação (botão direito › Importar › Desenho), escala 1:50, Posicionar origem, Converter escala com uma parede conhecida.
**Pronto:** Medir numa parede dá a espessura real, **reta** (dx ou dy = 0).

## Fase 2 · Iluminação e comandos → `builder-eletrica-lancar-pecas`
🔒 Tabela de áreas × método dos lúmens × nº de lâmpadas e potência. Lançar no centro / 1/4–3/4. Interruptores **no ponto exato do símbolo do arquiteto**, caixa dentro da parede, duplo/paralelo conforme legenda.
**Pronto:** toda lâmpada tem letra de comando; todo interruptor do arquiteto tem caixa na parede.

## Fase 3 · Tomadas e pontos específicos → `builder-eletrica-lancar-tomadas`
"Ponto paralelo" ligado; altura pela legenda; conjuntos quando tomada e interruptor dividem caixa; equipamentos com peça de uso específico.
🔒 Potências/BTU e peças quando o símbolo do arquiteto não bate com o cadastro.
**Pronto:** cada símbolo do arquiteto tem ponto lançado (conferir ambiente por ambiente com zoom).

## Fase 4 · QD e circuitos → `builder-eletrica-engenharia`, `builder-eletrica-circuitos-qd`
🔒 Posição do QD (centro de carga) e divisão de circuitos (proposta com NBR 5410).
QD em Altura 150, esquema 2F+N; Gerenciador › Adiciona circuito (Tipo e Esquema F+N/F+F certos); Definir circuito.
**Pronto:** nenhum ponto vermelho; todo ponto mostra número de circuito.

## Fase 5 · Entrada de serviço, medição, condutos → `builder-eletrica-circuitos-qd`
🔒 Lado da rua e concessionária. AL1 à frente do muro, QM1 no muro, Associar quadros AL1 > QM1 > QD1, condutos entre quadros (ramal enterrado = PEAD). Distribuir condutos; corrigir trecho a trecho (luz do teto desce pro interruptor; cargas grandes direto do QD).
**Pronto:** todo ponto ligado por conduto; associação montada.

## Fase 6 · Processar e verificar → `builder-analisar-projeto`
Processar (passar fiação, balancear, dimensionar, salvar). DR em WC/chuveiro, DPS no QD, peça do QD com capacidade ≥ circuitos + reserva.
🔒 Ajustes de seção pedidos pelo projetista (Fixar = Sim).
**Pronto:** Propriedades de AL1/QM1/QD1 e de **todos** os circuitos com Status Ok; QD sem aviso vermelho na planta; ΔV total ≤ 4%.

## Fase 7 · Planta limpa e arranjo → `builder-limpar-dwg`, `builder-pranchas-entrega`
Apagar símbolos/textos elétricos do arquiteto na base; Otimizar indicações e ajustes à mão; escala 1:25; legendas, notas (DXF em cm de papel), unifilar e quadro de cargas dentro de uma região de impressão.
🔒 Plano de folhas (tabela folha × formato × conteúdo) antes de gerar.
**Pronto:** a região contém tudo e cabe no formato.

## Fase 8 · Margem e prancha → `builder-pranchas-entrega`
Carimbo por script (`margens-builder/gerar_margem_casa_ana.py` como modelo; CONTEÚDO ≤ ~35 caracteres), área útil definida, Gerar pranchas, mover o desenho para dentro da margem.
**Pronto:** prancha com desenho dentro da margem e carimbo livre.

## Fase 9 · Entrega → `builder-pranchas-entrega`
DWG (Exportar, AutoCAD 2018, responder Sim para salvar), PDF (Imprimir › Salvar como PDF, margens 0), lista de materiais (Relatórios › Lista de materiais › Todas as redes → `margens-builder/lista_materiais_xlsx.py`). Copiar para a pasta de entrega.
**Pronto:** `python verificar_entrega.py "<pasta de entrega>"` (nesta pasta) passa sem FALHA e o carimbo do PDF foi olhado na imagem gerada.

## Tempo real do projeto-teste (referência)
~8 sessões. O que mais custou: cliques fora da linha da parede, escolha de símbolo × cadastro, entrada de serviço esquecida (todos os circuitos em ERRO), encaixe da prancha e carimbo. Os portões evitam refazer.
