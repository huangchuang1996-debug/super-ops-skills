# Ciência, psicologia e arco de cor

## Espaços de cor
| Espaço | Gamut | Gama | Uso |
|---|---|---|---|
| Rec.709 | HDTV | 2.4 (BT.1886) | entrega SDR (padrão da skill) |
| Rec.2020 | UHD amplo | PQ ou HLG | entrega HDR |
| DCI-P3 | cinema digital | 2.6 | projeção em sala |
| ACEScg / ACEScct | AP1 | linear / log | VFX e grading ACES |
| DaVinci YRGB | — | segue a mídia | workflow clássico do Resolve |
| DaVinci Wide Gamut / Intermediate | DWG | log | workflow moderno do Resolve |
| S-Log3 / S-Gamut3(.Cine) | Sony | log | Sony |
| V-Log / V-Gamut | Panasonic | log | Panasonic |
| C-Log3 / Cinema Gamut | Canon | log | Canon |
| LogC3 / AWG3 | ARRI | log | ARRI |
| BMD Film Gen5 | BMD Wide | log | Blackmagic |
| Apple Log | Rec.2020 | log | iPhone 15 Pro+ |

Log sem conversão = imagem lavada; nenhuma correção antes do CST. `source_log` no `grade.json` e `--log`
nos comandos fazem a conversão aproximada (curva oficial do fabricante + tone map fílmico, sem matriz
de gamut) para análise e para programas sem CST. Para entrega crítica: CST do Resolve ou LUT oficial.

## Alvos técnicos (Rec.709 SDR)
- Legal range 16–235 (8-bit) / 64–940 (10-bit); full range 0–255. Scopes em IRE 0–100.
- Pretos: 0–5 IRE (0–3 look denso; 5–8 = fade/pretos leitosos intencionais).
- Pele: 45–70 IRE conforme o tom de pele e a luz; sempre na skin tone line (~123° no vetorscópio).
- Altas: 90–95 IRE; nada acima de 100 IRE. Clip só intencional (bloom, janela estourada).
- Neutros (cinza, branco) com R=G=B no parade, exceto cast intencional do look.

## Ordem de operações (pipeline)
Limpeza (NR) → conversão (CST) → exposição → balanço → contraste → sombras → meios → altas →
saturação → pele → HSL secundária → look/LUT → polish (vinheta, grão, halation) → CST de saída.
Primária (técnica, por plano) antes do look (criativo, por cena). O LUT criativo nunca carrega exposição.

## Psicologia das cores
| Paleta | Comunica |
|---|---|
| Quentes (vermelho, laranja, amarelo) | aconchego, paixão, perigo, nostalgia, energia |
| Frias (azul, ciano, verde-azulado) | distância, tecnologia, melancolia, mistério, calma |
| Dessaturado | realismo, austeridade, memória, depressão, documentário |
| Alto contraste | drama, tensão, clareza moral, noir |
| Baixo contraste | sonho, ambiguidade, suavidade, neblina emocional |
| Pretos elevados (fade) | memória, nostalgia, leveza, estética de filme/redes |
| Verde-ciano | doença, estranheza, tecnologia fria, terror |
| Magenta/rosa | romance, artificialidade, néon, sonho |
Harmonias: complementar (teal × laranja: pele salta do fundo), análoga (calma, coesão), triádica (energia).
Referências de linguagem: Deakins (contraste motivado, cor por fonte de luz), Lubezki (luz natural,
baixo contraste), Hoyte van Hoytema (pretos densos, textura de película), Bradford Young (sub-exposição
deliberada, pele rica em sombra).

## Arco narrativo (exemplo)
- Ato 1: frio, dessaturado, contraste médio — estabelece o mundo.
- Ato 2: aquecimento gradual, saturação crescente — a tensão sobe.
- Clímax: contraste alto, saturação máxima.
- Resolução: volta a uma paleta mais suave.
Implemente com `adjust` por cena no `grade.json` (ex.: `{"warmth": -0.02, "saturation": 0.85}` no ato 1,
`{"warmth": 0.02, "saturation": 1.1, "contrast": 1.08}` no clímax). Mesma locação com ação contínua =
mesmo look; elipse temporal permite variação; dia→noite em degraus, nunca num corte só.

## Vídeo institucional/político
Câmera e cor calmas, pele em primeiro lugar, branco limpo levemente quente, céu e verde elegantes
(menos saturados), nada de looks pesados: comece do preset `institucional_limpo` com `strength` 0.6–0.8.

## Looks prontos (`colorist.py presets`)
teal_orange, noturno_ambar_ciano, pastel_quente, bleach_bypass, print_quente_classico, documental_neutro,
noir_frio, institucional_limpo, memoria_nostalgia, terror_verde. São pontos de partida; personalize
com `adjust` ou editando o `_look.json`. Formato de um look:
```json
{"name": "...", "contrast": {"amount": 1.08, "pivot": 0.435},
 "shadows": {"offset": [r, g, b]}, "midtones": {"power": [r, g, b]}, "highlights": {"slope": [r, g, b]},
 "saturation": 1.0, "hsl": {"green": [hue_graus, fator_sat, luz(-1..1)], "blue": [...]},
 "curve": {"black": 0.02, "white": 0.95, "s": 0.15}, "skin_protect": 0.6}
```
Faixas HSL: red, orange, yellow, green, cyan, blue, purple, magenta. `offset` + = mais daquela cor nas
sombras; `power` < 1 clareia aquele canal nos meios; `slope` > 1 aumenta aquele canal nas altas.
