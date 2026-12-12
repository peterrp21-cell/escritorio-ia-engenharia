# Agentes e skills de IA para engenharia

Skills e agentes que estou testando em projeto real, construindo em público. Cada pasta diz o que já foi testado e o que ainda não foi.

## 🏢 Escritório de projetos virtual com IA
**[`escritorio-ia/`](escritorio-ia/)** · como estou organizando um escritório de projetos conduzido pela IA: orquestrador, um roteiro por disciplina, portões onde o engenheiro decide e padrões que o escritório vai acumulando. Primeiro módulo pronto: a elétrica, logo abaixo.

## ⚡ Módulo 1 · Harness do projeto elétrico no AltoQi Builder
**[`skills-builder/`](skills-builder/)** · comece por [`builder-projeto-eletrico`](skills-builder/builder-projeto-eletrico/SKILL.md).

Um roteiro de 10 fases que fez a IA (Claude Code) levar um projeto elétrico residencial do DWG do arquiteto até a entrega quase sozinha: lançou lâmpadas, tomadas, quadro, circuitos e entrada de serviço, processou até tudo ficar Ok e exportou prancha em PDF, DWG e lista de materiais em Excel.

- 10 fases, cada uma com critério de pronto conferido
- Portões onde a IA propõe e o engenheiro decide (potência, quadro, circuitos, lado da rua)
- 12 skills de operação do Builder + verificador da entrega
- Testado numa casa de ~40 m² com 9 circuitos. Hidráulica e prédios ainda não.

Use por sua conta e confira tudo. Menos lançamento ponto a ponto. Mais engenharia.
