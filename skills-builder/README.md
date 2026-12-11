# Harness e skills do Builder para IA (laboratório)

12 skills que ensinam uma IA (Claude Code e outras que aceitam skills) a fazer um projeto elétrico residencial no AltoQi Builder, do DWG do arquiteto até a entrega: prancha em PDF e DWG e lista de materiais em Excel.

Saíram de um teste real num projeto pequeno: uma casa de cerca de 40 m² (sala, quarto, cozinha, WC e varanda), com 9 circuitos. A IA operou o programa pela tela e um projetista corrigiu. Cada correção virou regra escrita.

## Comece pelo harness
`builder-projeto-eletrico` conduz o projeto em 10 fases:

| Fase | O quê | Skill operada |
|---|---|---|
| 0 | Briefing (potências, tensão, lado da rua, carimbo) 🔒 | este arquivo |
| 1 | Arquitetura no croqui, escala e limpeza | `builder-importar-dwg`, `builder-limpar-dwg` |
| 2 | Iluminação e comandos 🔒 | `builder-eletrica-lancar-pecas` |
| 3 | Tomadas e pontos específicos 🔒 | `builder-eletrica-lancar-tomadas` |
| 4 | QD e circuitos 🔒 | `builder-eletrica-circuitos-qd`, `builder-eletrica-engenharia` |
| 5 | Entrada de serviço, medição e condutos 🔒 | `builder-eletrica-circuitos-qd` |
| 6 | Processar e corrigir até tudo Ok | `builder-analisar-projeto` |
| 7 | Planta limpa e arranjo | `builder-limpar-dwg` |
| 8 | Margem, carimbo e prancha 🔒 | `builder-pranchas-entrega` |
| 9 | Entrega (PDF, DWG, Excel) e conferência | `builder-pranchas-entrega` + `verificar_entrega.py` |

🔒 = portão: a IA propõe com justificativa e espera o ok do projetista. Decisão de projeto é de quem assina.

Cada fase tem um **critério de pronto** conferido na tela ou em arquivo (exemplos: a medição da parede sai reta; todos os circuitos com Status Ok; queda de tensão dentro do limite). O andamento de cada obra fica num `ESTADO-ELETRICO.md` (modelo em `modelo-estado.md`), pra retomar sem refazer diagnóstico.

## Arquivos de apoio
- `builder-projeto-eletrico/verificar_entrega.py`: confere a pasta de entrega (PDF em formato ISO, DWG válido, lista de materiais sem erro de casa decimal) e gera a imagem do carimbo pra conferência visual. Requer `pymupdf` e `openpyxl`.
- `builder-projeto-eletrico/lista_materiais_xlsx.py`: converte o relatório HTML "Lista de materiais" do Builder em planilha Excel. Requer `beautifulsoup4` e `openpyxl`. Uso: `python lista_materiais_xlsx.py "Lista de Materiais (Fiação).html" lista.xlsx`.
- `builder-processo-geral/scripts/`: gravação de tela em segundo plano (pra IA aprender vendo o projetista) e utilitário de comparação de quadros.

## Como ler
- **[confirmado]**: tem artigo público da Central de Ajuda AltoQi (link no fim de cada skill) ou foi validado no teste.
- **[a confirmar no teste]**: ainda não testado. Não confie sem conferir.
- As regras "do projetista" são decisões de um escritório. Troque pelas suas.

## Instalar
Copie as pastas `builder-*` para `~/.claude/skills/` (Claude Code) ou para a pasta de skills da sua ferramenta. A IA precisa conseguir controlar a tela (no Claude Code, computer-use).

## Limites honestos
- Testado em um projeto só, pequeno. Prédio, comercial e hidráulica ainda não.
- A IA opera pela tela, clicando como uma pessoa: funciona, mas é lenta e às vezes erra o clique. Não existe hoje um comando pra ela lançar peça direto no programa.
- Ela erra ponto, lê legenda do arquiteto de um jeito diferente do que você queria e precisa de conferência.
- Toda decisão de projeto (potência, posição do quadro, divisão de circuitos, seção de cabo) continua sendo do engenheiro.

Material do laboratório de IA na engenharia. Sem vínculo oficial com a AltoQi; os links apontam para a Central de Ajuda pública.
