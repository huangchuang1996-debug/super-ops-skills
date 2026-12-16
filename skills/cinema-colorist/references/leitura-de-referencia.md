# Como ler e descrever um frame de referência

Rode `colorist.py analisar REF.jpg --out COR/analise`, abra com Read a referência e o `_scopes.jpg`,
e use os números do JSON (`analise.json`) para sustentar o que você vê. Escreva para a pessoa nesta ordem:

1. **Sombras** — `IRE.preto_p0.5` e `sombras_p5`: preto puro (<1.5 IRE), denso, ou elevado (>6 IRE = fade).
   Cast nas sombras (`zonas.shadows.abs`, leitura `cast_sombras`): teal/azul é o mais comum em looks de cinema.
2. **Meios-tons** — `meio_tom_p50` e `cast_meio_tons`: temperatura dominante, cast intencional
   (âmbar, verde, magenta). É onde a pele vive: veja `pele.luma_mediana_IRE` e `pele.desvio_da_linha`.
3. **Altas luzes** — `altas_p95`, `pico_p99.5`, `clip_pct`: clip intencional (bloom/halation — olhe se há
   brilho avermelhado em volta das luzes) ou roll-off suave (pico < 90 IRE = altas contidas, "filme").
4. **Saturação** — `croma_mediana` (≈ <0.035 dessaturado, 0.035–0.075 moderado, > 0.075 saturado),
   `faixas_matiz` (quais cores dominam e quanta croma cada uma tem): o que está saturado, o que foi apagado
   (céu e folhagem costumam ser contidos), a pele foi preservada?
5. **Curva** — `contraste_p5_p95` (> 0.78 S acentuado, 0.58–0.78 médio, < 0.58 suave/low-con) somado a
   pretos e altas: S acentuado (drama), S invertida/lavada (sonho, memória), linear (documental).
6. **Pele / skin tone line** — `pele.desvio_da_linha` em graus: positivo puxa para amarelo/verde, negativo
   para vermelho/magenta; |desvio| < 6° está na linha.
7. **Emulação de filme** — `grao` (> 1.6 = grão/ruído visível), `vinheta_canto_centro` (< 0.7 = vinheta),
   halation (veja a imagem), bleach bypass (baixa croma + contraste alto).
8. **Faixa dinâmica** — onde estão sombras/meios/altas em IRE e quanto da escala o frame usa.
9. **Paleta** — `paleta` (5 cores dominantes com %) e o esquema (complementar, análogo, monocromático).
10. **Leitura emocional** — o que essa combinação comunica (tabela em `ciencia-e-psicologia-da-cor.md`)
    e como isso serve (ou não) à cena da pessoa.

Exemplo de resposta curta:
> Pretos elevados (~7 IRE) com cast ciano; meios neutros-quentes, pele a 58 IRE e 3° da linha (preservada);
> altas contidas, pico 88 IRE, sem clip — roll-off de filme. Saturação moderada concentrada em laranja/
> âmbar; verdes e azuis apagados. Curva em S suave. Grão leve. Leitura: melancolia calorosa, memória.
> Para seu material (Rec.709 de celular, pretos densos e verde saturado) o LUT vai: levantar pretos,
> esfriar sombras, conter altas, apagar verdes e manter a pele.

## Como o LUT de referência é ajustado (e como conferir)
O `fit_look` não casa o histograma inteiro — isso mistura conteúdo com look (rochas escuras numa referência
escureceriam uma praia clara). Ele mede a **assinatura** dos dois frames e itera até o resultado bater:
- sempre seguem a referência: **piso de preto, teto das altas, croma, casts dos neutros por zona**
  (medidos nos mesmos pixels neutros da origem, como um cartão cinza), **saturação/matiz por faixa de cor**;
- só seguem na proporção da **semelhança de conteúdo** (distribuição de matizes): **meio-tom e contraste
  interquartil**. Mesmo conteúdo (1,0) → casa tudo; conteúdo diferente (0,0) → meio-tom anda só 35%.
- Croma: a pele manda quando há pele plausível (0,5–25% do quadro; areia/madeira não contam). Sem pele, o
  alvo fica sempre entre origem e referência.
O comando `lut` e o `look.json` trazem a tabela **referência / origem / alvo / resultado**. Leia-a: se o
resultado não bate com o alvo, ou o alvo não faz sentido para a cena, ajuste o `_look.json` à mão
(campos `curve` {black, white, s, gamma}, `saturation`, `hsl`) e confira a prévia de novo — o colorista
decide; o ajuste automático é o ponto de partida.

Limites honestos: a análise mede a assinatura cromática do frame, não a luz do set. Conteúdo muito
diferente ainda pede olho: confira a prévia, use `--strength` menor se exagerar, prefira referências com
pele/neutros e ofereça 2–3 variações.
