# CapCut (PC) — grading automático no rascunho do projeto

## Como funciona
O CapCut não tem nós, mas tem **camadas de ajuste** (faixa "Ajuste") e, em cada clipe ou camada,
Ajustes (brilho, contraste, saturação, temperatura...), **HSL** de 8 cores, curvas e **LUT** (.cube).
O projeto é um JSON (`draft_content.json`, espelhado em `template-2.tmp` e `Timelines/<id>/`).
A skill edita esse rascunho com o **CapCut fechado** e monta a estrutura de colorista:

| Onde | Nome no CapCut | Função | Conteúdo |
|---|---|---|---|
| cada clipe | LUT `CC_NORM_Pxxx` | correção primária do plano (exposição + balanço, casado com a âncora da cena; com Log, inclui a conversão) | LUT exato, intensidade 100% |
| faixa de ajuste | `CC 1 CONTRASTE` | contraste do look | LUT `_CONTRASTE` da cena |
| faixa de ajuste | `CC 2 SOMBRAS-MEIOS-ALTAS` | cast de sombras/meios/altas | LUT `_SMH` |
| faixa de ajuste | `CC 3 SATURACAO` | saturação global | LUT `_SATURACAO` |
| faixa de ajuste | `CC 4 HSL` | saturação/matiz por cor | **HSL nativo** do CapCut (8 cores, editável) |
| faixa de ajuste | `CC 5 LOOK CURVA` | curva do look | LUT `_CURVA` |

**Uma camada de ajuste POR PLANO** em cada faixa (padrão): cada bloco começa e termina junto com o seu clipe
e tem materiais próprios (LUT e HSL). No CapCut uma camada longa afeta todos os planos que cobre — qualquer
retoque vazaria para a cena inteira; por plano, a pessoa dosa a intensidade do LUT ou mexe no HSL de um
plano sem tocar nos outros. O look é o mesmo para os planos da cena (mesmo LUT), então a coerência se mantém.
Planos sobrepostos (vídeo em trilhas empilhadas) ganham uma faixa extra da mesma função (`CC 1 CONTRASTE (2)`).
`--camadas cena` volta ao modo antigo (um bloco cobrindo a cena). `--modo simples`: só a faixa `CC LOOK`
com o LUT completo (para quem quer o mínimo de camadas).

**Look por clipe contra a mesma referência** (quando os planos têm luzes muito diferentes — sol, sombra,
interior, céu): ponha `"scene"` = índice do plano em cada item do `shots.json` e use a referência em
`defaults` do `grade.json`. Cada plano ganha a própria assinatura ajustada até bater com a referência (veja a
tabela alvo/resultado de cada um) e o seu próprio LUT. Retoques por plano entram em `scenes.<n>`: `wb: keep`
em céu nublado sem neutro e em golden hour, `strength` menor no pôr do sol, `adjust.saturation` quando a pele
puxa a croma para cima ou um céu fica berrante. Validado no CapCut com 7 planos S-Log3 e referência de
fantasia gótica.

## Comandos
```
SKC="$SK/scripts/capcut/capcut_colorist.py"
uv run --project "$SK" python "$SKC" listar                         # acha o projeto (pasta e nome)
uv run --project "$SK" python "$SKC" exportar --projeto "<nome ou pasta>" --out COR
#  (escreve COR/grade.json com "nle": "capcut")
uv run --project "$SK" python "$SK/scripts/colorist.py" plano --shots COR/shots.json --config COR/grade.json --out COR/plano
#  (confira COR/plano/previews/contact_sheet.jpg)  -> peça para FECHAR o CapCut
uv run --project "$SK" python "$SKC" aplicar --projeto "<nome>" --plan COR/plano/plan.json [--modo modular|simples] [--camadas plano|cena]
uv run --project "$SK" python "$SKC" restaurar --projeto "<nome>"   # volta ao rascunho de antes da 1ª aplicação
```
- `exportar` tira o frame do meio de cada clipe direto do arquivo de mídia (ffmpeg). Mídia offline = sem frame.
- **Clipe com vários planos dentro** (montagem exportada, reel de câmera): rode antes
  `capcut_colorist.py dividir --projeto P [--clipe N]` — detecta os cortes (limiar 0.1, funciona em Log,
  onde o detector padrão falha) e divide o segmento no frame exato da mídia; mostre os cortes para a pessoa
  e confira numa folha de quadros (`ffmpeg -vf "fps=1/4,scale=240:-2,tile=6x5"`). Com `--cortes` você passa
  os tempos à mão. Depois: `exportar` → um plano por pedaço.
- **Material Log** (ex.: Sony FX3 S-Log3): a Sony marca o arquivo como bt709, então o CapCut NÃO converte —
  o Log entra cru. Confirme pelos valores de código (`analisar` sem `--log`: preto ~0,09–0,16, meio-tom
  ~0,40–0,50, altas comprimidas < 0,8 = Log) e coloque `"source_log": "slog3"` no `grade.json`. O LUT
  `CC_NORM` de cada plano passa a carregar a conversão completa (curva S-Log3 → linear → matriz
  S-Gamut3.Cine→709 → tone map fílmico → 709) + exposição + balanço. As camadas de look trabalham já em 709.
- **Vídeo HDR (iPhone grava HLG/BT.2020 10-bit por padrão)**: o CapCut converte para SDR antes dos ajustes
  e LUTs. O `exportar` detecta HLG/PQ e extrai o frame já convertido (tone map hable, 203 nits — conferido
  contra a miniatura `draft_cover.jpg` que o CapCut renderiza: ~2 IRE de diferença). Nunca analise HDR cru:
  sai ~15 IRE mais claro e lavado. Para checar, compare o frame com `draft_cover.jpg` do projeto.
- Clipes que já têm ajustes manuais do CapCut (brilho, realce etc.) mantêm esses ajustes; o LUT NORM entra
  junto. Se os ajustes antigos forem fortes, avise a pessoa ou zere-os antes.
- `aplicar` faz backup (`_cinema_colorist_backup/original` na 1ª vez, depois com data), copia os LUTs para
  `%LOCALAPPDATA%\CapCut\User Data\Resources\Lut\CinemaColorist\<projeto>\` e é idempotente
  (remove tudo com prefixo CC e recria). Recusa rodar com o CapCut aberto.
- O CapCut não tem marcadores de cena: o plano agrupa por conteúdo. Confirme as cenas com a pessoa e,
  se precisar, escreva `"scene"` em cada plano do `shots.json` antes do `plano`.

## Ordem de operações (se a pessoa quiser refinar à mão)
1. Clipe: LUT NORM (já aplicado) → se precisar, Brilho/Temperatura do clipe para acertar o match.
2. Camadas de ajuste de cima para baixo dão o look; dose a intensidade de cada LUT.
3. HSL: laranja/vermelho = pele (mexa pouco), azul = céu (dessaturar dá elegância), verde = folhagem
   (dessaturar ou puxar para teal/amarelo conforme o look).
4. Efeitos finais (grão, vinheta) numa camada própria por cima de tudo.
Manter coerência: novos planos na cena → reexporte e reaplique (o processo refaz tudo sem duplicar).

## Limitações a dizer
Sem scopes profissionais (use o `analisar` da skill para ler os scopes), processamento 8-bit (banding
em ajustes fortes — por isso a skill limita os ganhos), HSL simples, sem suporte nativo a Log/ACES
(a conversão Log vai embutida no LUT NORM e é aproximada — para material Log crítico, prefira Resolve),
importação de LUT pode exigir CapCut Pro em algumas versões (alternativa grátis: refazer à mão com os
números do `plan.json` e os sliders, ou usar o modo simples). O formato do rascunho é interno do CapCut:
testado na versão 9.6 deste computador; versões futuras podem mudar — sempre abra e confira, e use
`restaurar` se algo não carregar.
