---
name: builder-eletrica-engenharia
description: Use ao tomar decisões de engenharia no projeto elétrico residencial (posição do QD, divisão de circuitos, previsão de carga, seção de condutor, circuitos dedicados, DR) antes de lançar no AltoQi Builder. Complementa as skills de operação builder-eletrica-*.
---

# Engenharia do projeto elétrico residencial (NBR 5410:2004)

Critérios pra decidir **o quê** lançar. O **como** operar no Builder está em `builder-eletrica-lancar-pecas`, `builder-eletrica-lancar-tomadas` e `builder-eletrica-circuitos-qd`.
Marca: **[confirmado]** = fonte técnica citada; **[a confirmar]** = só prática usual ou fonte fraca, perguntar ao projetista.
Decisão de projeto é do projetista: propor com a justificativa e esperar o ok.

## 1. Posição do QD
- **Centro de carga** [confirmado]: o mais perto possível do centro de carga, sem ferir o projeto civil (USP: https://edisciplinas.usp.br/mod/resource/view.php?id=3048637).
- Equilibra economia de condutores/eletrodutos e estética (Poli/USP: https://edisciplinas.usp.br/pluginfile.php/7801959/mod_resource/content/1/PRJ.pdf).
- **O local do QD vem primeiro**; o traçado de eletrodutos e circuitos parte dele (manual Procobre, cópia UFRJ: https://www.coe.ufrj.br/~kleber/INST_ELET_RES_PARTE_02.pdf).
- Na prática: perto das cargas pesadas (chuveiro, fogão/cooktop, micro-ondas, ar).
- [a confirmar] Altura de instalação (~1,50 m usual), não instalar em banheiro/área molhada nem atrás de porta, espaço livre à frente. Nenhuma fonte confiável confirmou esses itens.
- projeto-teste (06/12/2026): o projetista pôs o QD na parede de baixo da cozinha, junto à porta do quarto (centro geométrico da casa), e não na parede do WC que eu tinha proposto.

## 2. Divisão de circuitos
- **Equipamento com corrente nominal > 10 A → circuito independente** (9.5.3.1) [confirmado] (O Setor Elétrico: https://www.osetoreletrico.com.br/a-divisao-da-instalacao-em-circuitos-conforme-a-abnt-nbr-54102004/).
- **TUGs de cozinha, copa e área de serviço em circuitos exclusivos** [confirmado] (mesma fonte).
- Iluminação separada de tomadas: prática corrente [a confirmar o texto exato].
- A norma **não fixa nº máximo de tomadas por circuito** [confirmado] (Engehall: https://engehall.com.br/disjuntor-para-tomadas-quantas-por-circuito/). Os limites de 1270 VA (127 V) e 2200 VA (220 V) por circuito são prática de mercado [a confirmar].
- **Ar-condicionado em disjuntor exclusivo** [confirmado] (manual Britânia).
- **DR em banheiro e áreas molhadas** [confirmado] (Sienge: https://sienge.com.br/blog/nbr-5410/). DR em tomadas externas e critérios de DPS [a confirmar].

## 3. Previsão de cargas (9.5.2)
- **Iluminação (9.5.2.1)** [confirmado]: até 6 m² → 100 VA; acima → 100 VA nos primeiros 6 m² + 60 VA por 4 m² inteiros (UFV: https://gesep.ufv.br/wp-content/uploads/2021/07/Aula-6-previsaodecargas.pdf).
- **TUG (9.5.2.2)** [confirmado]: banheiro, cozinha, copa, área de serviço → 600 VA por ponto até 3 pontos, 100 VA nos excedentes (cada ambiente separado; se o conjunto passar de 6 tomadas, admite 600 VA pra 2 pontos). Demais cômodos → 100 VA por ponto (UFV/UFRJ).
- Nº mínimo de tomadas por cômodo [a confirmar no texto da norma].
- Quantidade de lâmpadas: método dos lúmens (ver `builder-eletrica-lancar-pecas`).

## 4. Condutores
- **Cobre: 1,5 mm² iluminação; 2,5 mm² tomadas e força** [confirmado] (EPUSP; Cidesp: https://cidesp.com.br/conteudo/tabela-de-bitola-de-fio-nbr-5410-guia-completo).
- **Queda de tensão no circuito terminal ≤ 4%**; acima disso, aumentar a bitola [confirmado] (Sienge). O limite de 7% somando alimentador e terminal [a confirmar].

## 5. Valores típicos de equipamentos
- **Chuveiro 7500 W / 220 V**: ≈34 A; cabo 6 mm²; disjuntor exclusivo 40 A curva C; até ≈35 m com 6 mm², acima de ≈30 m usar 10 mm² e 50 A [confirmado] (Lorenzetti via Canaltech: https://canaltech.com.br/eletro/chuveiro-de-7500-w-precisa-de-fio-mais-grosso-veja-como-calcular/).
- **Split 18000 BTU/h / 220 V**: 1750–1950 W, 8–9,1 A em refrigeração [confirmado] (LG). Disjuntor 15–20 A curva C com 2,5 mm² [a confirmar no manual do modelo].
- Micro-ondas, cooktop/fogão 3300 W, geladeira [a confirmar]: usar a potência da peça do cadastro do Builder e o manual do fabricante.

## Resultado aprovado no projeto-teste (11/12/2026)
- 9 circuitos como na proposta abaixo; WC e chuveiro com DR 30 mA; DPS 175 V / 8 kA no QD1; QD chapa pintada 20 disj.; ar condicionado fixado em 4 mm² (fase e terra) por pedido do projetista, "por segurança", mesmo o cálculo pedindo 2,5.
- Entrada: AL1 15 kVA, QM1 cabo 25 mm², disjuntor 80 A, ramal enterrado em PEAD 1.1/4".
- Lição: o projetista tende a superdimensionar cargas de ar/força por margem; perguntar se quer seção mínima ou com folga.

## Proposta de circuitos (modelo, projeto-teste; validar com o projetista antes de lançar)
Bifásico 127/220 V, esquema 2F+N.
1. Iluminação (8 × 24 W ≈ 192 W), 127 V, 1,5 mm².
2. TUG sala + quarto, 127 V, 2,5 mm².
3. TUG cozinha (exclusivo, 9.5.3), 127 V, 2,5 mm².
4. TUG WC (exclusivo, com DR), 127 V, 2,5 mm².
5. Chuveiro 7500 W, 220 V, 6 mm², 40 A, DR.
6. Ar split 18000 BTU, 220 V, 2,5 mm² (a confirmar disjuntor).
7. Cooktop/fogão 3300 W, 220 V (dedicado, > 10 A).
8. Micro-ondas (dedicado se > 10 A).
9. Geladeira (dedicado, prática usual).
