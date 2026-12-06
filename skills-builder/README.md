# Skills do Builder para IA (laboratório, em teste)

9 skills que ensinam uma IA (Claude Code, Codex e outras que aceitam skills) a operar o AltoQi Builder num projeto de instalações: importar a arquitetura, acertar escala e origem, lançar lâmpadas, interruptores e tomadas, montar circuitos e processar.

Saíram de um teste real num projeto pequeno (uma casa), com a IA operando o programa pela tela e um projetista corrigindo. Cada correção virou regra escrita.

## Como ler
- **[confirmado]**: tem artigo público da Central de Ajuda AltoQi (link no fim de cada skill) ou foi validado no teste.
- **[a confirmar no teste]**: ainda não testado. Não confie sem conferir.
- As regras "do projetista" são decisões de um escritório. Troque pelas suas.

## Ordem
Comece por `builder-processo-geral` (índice). Depois: `builder-importar-dwg` → `builder-limpar-dwg` → elétrica (`builder-eletrica-lancar-pecas`, `builder-eletrica-lancar-tomadas`, `builder-eletrica-circuitos-qd`) ou hidráulica (`builder-hidro-lancar-pecas`, `builder-hidro-conectar-tubulacao`) → `builder-analisar-projeto`.

## Instalar
Copie as pastas `builder-*` para `~/.claude/skills/` (Claude Code) ou para a pasta de skills da sua ferramenta.

## Versão aberta
Esta é a versão essencial: o fluxo e as regras básicas, que já funcionam. Os detalhes que fazem a IA acertar de primeira (ajustes de captura, como clicar a parede, leitura da legenda do arquiteto, conjuntos do cadastro e critério de quantidade de lâmpadas) ficam na versão completa, no curso de Instalações MEP com IA.

## Limites honestos
- A IA ainda não trabalha sozinha. Ela erra ponto, clica linha errada e precisa de conferência.
- A hidráulica ainda não foi testada.
- Toda decisão de projeto (potência, altura, qual peça usar) continua sendo do engenheiro.

Material do laboratório de IA na engenharia. Sem vínculo oficial com a AltoQi; os links apontam para a Central de Ajuda pública.
