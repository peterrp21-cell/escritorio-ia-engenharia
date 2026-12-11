---
name: builder-processo-geral
description: Use como índice do fluxo de projeto de instalações no AltoQi Builder. Dá a ordem dos passos e aponta qual skill chamar em cada etapa, separando as trilhas hidráulica e elétrica.
---

# Processo geral — projeto de instalações no AltoQi Builder

Índice do fluxo. **Regra fixa: cada disciplina em croqui/análise separados. Nunca misturar.** A ordem entre as disciplinas quem decide é o projetista (no projeto-teste, em 29/11/2026, ele escolheu a **elétrica primeiro**).

## Etapas comuns (as duas disciplinas)
1. **Importar a arquitetura** → `builder-importar-dwg` (botão direito na disciplina › Importar › Desenho).
2. **Origem e escala ANTES de lançar qualquer coisa** → `builder-importar-dwg` (seção "Jeito do projetista"): escala na barra de baixo, Posicionar origem, Converter escala com uma parede conhecida em zoom bem alto, conferir com o Medir (medida reta).
3. **Limpar/preparar o DWG** → `builder-limpar-dwg`.
4. (Criar o croqui da disciplina que vai lançar.)

## Operar o Builder pela tela (aprendizados de 29/11/2026)
- Usar o **computer-use** (pedir acesso ao "AltoQi Builder"). O PowerShell caseiro perdia o foco pro app do Claude.
- **Ctrl+A abre "Abrir arquivo"**, não seleciona tudo. Pra selecionar tudo: Enquadrar e fazer janela com dois cliques.
- Clique de precisão (faces de parede, pontos) só com **zoom bem alto**. Com zoom baixo as linhas ficam coladas e o snap pega a linha errada.
- **Salvar:** ícone **"Salvar edificação"** na barra de acesso rápido (4º ícone; tooltip "Salva todos os croquis da edificação"). O 5º é "Salvar desenho" (só a janela atual). Não usar atalhos às cegas (Ctrl+A = Abrir).
- O **Desfazer** do Builder voltou só um passo depois de um Converter escala. Não contar com ele pra voltar várias etapas.
- Na dúvida sobre o jeito certo, **pedir pro projetista fazer enquanto o agente grava a tela** (ver `scripts/gravar-tela.ps1`) e depois transcrever o passo a passo.

- **Gravar demonstração do projetista:** `scripts/gravar-tela.ps1` em segundo plano (1 quadro/s, tela inteira) e depois `scripts/quadros-que-mudam.py` pra tirar folhas de contato. Não gravar por screenshot do computer-use (pisca e perde o clique do projetista).

## Operar pela tela: lições de 07-08/12/2026
- Coordenadas do computer-use: quadro de 1456x819; screenshot em escala 0.6 → coordenada real = coordenada da imagem / 0.6.
- Se der "No applications are granted", refazer o request_access pro "AltoQi Builder". O Builder tem que estar na frente: Explorer, Gerenciador de Tarefas ou Chrome na frente bloqueiam o clique.
- **Diálogos de arquivo:** o campo Nome não aceita caminho curto (PROJETISTA~1) nem a pasta temporária; copiar o arquivo pra uma pasta normal. Antes de digitar o nome, trocar o **tipo de arquivo** (vem em *.cad) e clicar dentro do campo Nome.
- "App not responding": esperar ~10 s e repetir. Não empilhar cliques.
- Submenus de clique direito (ex.: Margens › Novo, Gerar planilhas, Relatórios) **não abrem com hover sintético**. Usar o **teclado**: clique direito, Up/Down até o item, Right abre o submenu, Enter escolhe (confirmado 11/12/2026).
- **Inserir arquivo** pede a posição: digitar `0,0` + Enter na barra de comando.
- Ctrl+N cria um desenho avulso; F12 = Salvar como (.cad).
- Prancha abre por clique direito › Abrir. Duplo clique não abre.
- Um só processo do Builder. `open_application("AltoQi Builder")` com ele já aberto só traz a janela pra frente (testado 11/12/2026). Se o Explorer abrir por cima depois de exportar, usar open_application de novo.

## Boas práticas validadas pelo projetista (projeto-teste, 29/11/2026)
- **Elétrica, quantidade de lâmpadas:** calcular por ambiente (área × iluminância, método dos lúmens, mínimo 1 ponto por cômodo), mostrar a tabela de áreas, conta e premissas, e só então lançar. Detalhes em `builder-eletrica-lancar-pecas`.
- Medir áreas sem depender de clicar cantos: calibrar cm/pixel com o Medir e ler as dimensões na imagem ampliada.
- Decisão de projeto (potência, quais símbolos do arquiteto valem) é do projetista: perguntar antes, deixar as premissas explícitas e fáceis de trocar.
- Lançar 1 peça, conferir, e só depois lançar o resto em lote.

## Trilha HIDRÁULICA (ordem entre disciplinas: quem decide é o projetista)
4. **Lançar peças hidrossanitárias** → `builder-hidro-lancar-pecas`.
5. **Conectar a tubulação** → `builder-hidro-conectar-tubulacao`.
6. **Processar e analisar** → `builder-analisar-projeto` (verificação visual; sem MCP para hidro).

## Trilha ELÉTRICA (croqui separado)
**Projeto elétrico completo, do zero à entrega: seguir o harness `builder-projeto-eletrico`** (fases, portões de decisão do projetista e critérios de pronto). As linhas abaixo são só o mapa.
7. **Lançar tomadas** → `builder-eletrica-lancar-tomadas`.
8. **Lançar pontos de luz, comandos e condutos** → `builder-eletrica-lancar-pecas`.
9. **Criar circuitos e montar o QD** → `builder-eletrica-circuitos-qd`.
10. **Entrada de serviço, medição e associar quadros** → `builder-eletrica-circuitos-qd` (sem isso todos os circuitos dão ERRO).
11. **Processar e analisar** → `builder-analisar-projeto` + Propriedades no Gerenciador (o MCP de leitura falhou no projeto-teste).
12. **Limpar a planta** → `builder-limpar-dwg`.
13. **Pranchas, PDF, DWG e lista de materiais em Excel** → `builder-pranchas-entrega`.

## Ordem interna recomendada da elétrica
Config → pontos de luz/comandos → tomadas → quadros/circuitos → condutos/fiação → pranchas.

## Limitações conhecidas (Fase 1)
- **Sem tool de escrita** no MCP do Builder. O lançamento é feito pela tela (computer-use), que funcionou no projeto-teste, mas é lento e depende de zoom/clique exato. Execução por API fica para quando a AltoQi criar essa tool (achado nº 1).
- **Hidráulica não tem MCP de leitura**: verificação só visual/por processamento.
- Nomes de menu variam por versão; cada skill marca o que é **[confirmado]** x **[a confirmar no teste]**.

## Fonte base
- Central de Ajuda AltoQi: https://suporte.altoqi.com.br/hc/pt-br
