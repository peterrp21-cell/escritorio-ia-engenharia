# Escritório de projetos virtual com IA

Estou construindo, em público, um escritório de projetos conduzido quase todo pela IA. Ela trabalha numa máquina própria e chama o engenheiro só quando a decisão é de engenharia. Aqui fica a versão aberta e resumida da ideia; o detalhe fino fica para o escritório e para o curso.

## Como ele é organizado
```
PESSOAS      o engenheiro decide nos portões (de qualquer lugar)
RECEPÇÃO     um orquestrador entende o pedido e acha a obra
ÁREAS        projetos (uma disciplina por roteiro) · depois comercial, entrega, obra, financeiro
CAPACIDADES  skills que sabem operar cada software (Builder, Eberick...)
EXECUÇÃO     uma máquina, uma fila para a tela, notificações
DADOS        uma pasta por obra · registro de decisões · padrões do escritório
```

## As ideias que seguram tudo
- **Um orquestrador na porta.** Você pede "faz o elétrico da obra X" e ele acha a obra, confere se tem o que precisa e chama o roteiro certo. Se a área ainda não existe, ele diz que não existe em vez de improvisar.
- **Um roteiro por disciplina, todos com o mesmo contrato:** entradas, fases com critério de pronto, portões, estado salvo em arquivo, saídas e conversa com as outras disciplinas. Disciplina nova entra sem mexer no resto.
- **Portões com padrão.** Antes de perguntar, a IA confere se o escritório já decidiu aquilo antes. Decisão que se repete vira padrão, com aprovação do engenheiro, e deixa de ser perguntada.
- **Tudo registrado.** Cada decisão fica anotada na obra e no histórico do escritório. É isso que faz o próximo projeto sair melhor.
- **Obra fora do Git.** O repositório guarda como o escritório trabalha; projeto e dado de cliente ficam na máquina.

## Onde está
| Módulo | Situação |
|---|---|
| Elétrica residencial no Builder | pronto e aberto em [`skills-builder/`](../skills-builder/) |
| Hidráulica (água fria) no Builder | em validação na obra de teste: lançada, processada sem erro, ajustes finais |
| Sanitário, pluvial | em construção |
| Estrutural (Eberick) | depois |
| Comercial, entrega, suporte à obra, financeiro | depois da engenharia |

## Hidráulica: o que a prática ensinou até aqui
- A rede nasce da caixa d'água, não dos pontos. Ponto solto em planta fica sem altura e sem aparelho.
- A altura de cada trecho se decide antes de clicar. Tubo diagonal não existe.
- Cada ambiente tem o seu registro de gaveta, para manutenção.
- A entrada de água é uma rede própria, do hidrômetro até a caixa.
- Depois de processar, cada aviso é conferido um a um. Pressão abaixo do necessário é decisão do engenheiro.

O roteiro completo ainda está sendo validado; entra aqui quando estiver testado.

## Modelo de pasta da obra
```
2026-001-nome-da-obra/
├── obra.md          briefing comum a todas as disciplinas
├── estado/          onde cada disciplina parou
├── pendencias.md    o que está esperando decisão
├── decisoes.md      o que foi decidido nesta obra
├── entrada/         arquitetura e documentos do cliente
├── trabalho/        arquivos dos softwares
└── entrega/         PDF, DWG, planilhas por disciplina
```

Menos lançamento ponto a ponto. Mais engenharia.
