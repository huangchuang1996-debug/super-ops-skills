# DaVinci Resolve — grading automático com árvore de nós por função

## O que a automação faz (e o que a API do Resolve não deixa fazer)
A API de scripting do Resolve **não cria nós**. Ela consegue: aplicar uma nota salva (.drx) num clipe,
ler o rótulo de cada nó, gravar **CDL (slope/offset/power/saturação) em qualquer nó**, carregar **LUT em
qualquer nó**, criar **grupos de cor**, versões locais e cor de clipe, exportar frames e stills.
Por isso o fluxo é: um **modelo de 14 nós rotulados** é montado uma vez → salvo como `.drx` → a skill
aplica o modelo em cada plano e escreve os valores de cada função no nó certo, achando o nó pelo rótulo.
Qualificadores, power windows, CST, NR, grão e halation não são acessíveis pela API: ficam no modelo
(configurados uma vez) ou são ajustados à mão, e você explica isso.

## Modelo de nós (monte uma vez — ~3 min)
Página Color, num clipe qualquer: botão direito > Reset All Grades and Nodes. Crie 13 nós seriais
(Alt+S) e rotule cada um (clique direito no nó > Node Label) **exatamente com o número na frente**:

| Nó | Rótulo | Função | Ferramentas | Quem preenche |
|---|---|---|---|---|
| 1 | `01 DENOISE` | limpeza técnica: NR espacial/temporal, deband, defringe | Motion Effects (Studio) | você, se precisar (desligado no modelo) |
| 2 | `02 CST ENTRADA` | Log → espaço de trabalho | Color Space Transform FX | **no modelo**: Input = câmera, Output = Rec.709/DWG |
| 3 | `03 EXPOSICAO` | normalização técnica: pretos/meios/altas nos alvos | CDL → Offset/Gain/Gamma | **skill (por plano)** |
| 4 | `04 BALANCO BRANCO` | temperatura/tint, neutros neutros | ganhos RGB | **skill (por plano)** |
| 5 | `05 CONTRASTE` | curva principal em torno do pivô 0.435 | Contrast/Pivot | **skill (por cena)** |
| 6 | `06 SOMBRAS` | densidade e cast das sombras | Offset RGB | **skill (por cena)** |
| 7 | `07 MEIO-TONS` | cast/brilho dos meios (pele vive aqui) | Gamma RGB | **skill (por cena)** |
| 8 | `08 ALTAS LUZES` | cast e nível das altas, roll-off | Gain RGB | **skill (por cena)** |
| 9 | `09 SATURACAO` | saturação global | Saturation | **skill (por cena)** |
| 10 | `10 PELE` | isolar/proteger pele | Qualifier HSL + window | você (modelo pode ter um qualifier de pele genérico) |
| 11 | `11 HSL` | saturação/matiz por faixa (céu, folhagem, práticas) | LUT `_HSL.cube` | **skill (por cena)** |
| 12 | `12 LOOK LUT` | curva tonal do look (toe/shoulder/fade) | LUT `_CURVA.cube` (ou `_FULL` no modo lut) | **skill (por cena)** |
| 13 | `13 POLISH` | vinheta, grão, halation, blur/sharpen | Film Grain, Halation (Studio), Vignette | você |
| 14 | `14 CST SAIDA` | espaço de trabalho → entrega (Rec.709 2.4) | CST FX | no modelo, só em workflow DWG/ACES |

Workflow simples (Rec.709 de celular/câmera): deixe 02 e 14 vazios (desligados). Workflow Log em
DaVinci YRGB: 02 = CST Câmera → Rec.709 Gamma 2.4 (com tone mapping DaVinci) e 14 vazio.
Workflow DWG: 02 = Câmera → DaVinci Wide Gamut/Intermediate, 14 = DWG → Rec.709 2.4.
Atenção: os valores CDL e LUTs da skill foram calculados em Rec.709 display; em DWG os nós 03–12
operam em DaVinci Intermediate e o resultado muda — para DWG prefira `resolve_mode: "lut"` com o LUT
`_FULL` no 12 colocado DEPOIS de um CST DWG→709 (ou explique o ajuste manual).

Os nós podem ter só o nome ("CONTRASTE", "CST ENTRADA"...) ou o número ("05 CONTRASTE"); com exatamente
14 nós sem rótulo reconhecível, vale a ordem da tabela.

Depois, salve o modelo:
- Studio: `uv run --project "$SK" python "$SK/scripts/resolve/resolve_colorist.py" capturar-modelo`
- **Gratuito**: a API de exportar stills NÃO funciona (testado no 20.3: `ExportStills` devolve false em
  qualquer pasta/formato, até jpg). Exporte à mão UMA vez: Gallery → botão direito no still → Export →
  tipo .drx → salve na pasta de trabalho. Depois mova para `<COR>\_modelo\cinema_colorist_14nos.drx` e rode
  `resolve_colorist.py guardar-modelo --work <COR>` (copia para `<skill>/assets/templates/`, vale para todos
  os projetos; o `instalar-menu` de outros projetos já copia de lá).
Aplicar o modelo nos planos (`ApplyGradeFromDRX`), ler rótulos, `SetCDL`, `SetLUT`, grupos e versões
funcionam no gratuito.

## Studio x gratuito
- **Studio**: scripting externo (Preferences > System > General > External scripting using: **Local**).
  Claude roda tudo sozinho: `status`, `exportar`, `aplicar`.
- **Gratuito**: só scripts de dentro do Resolve (Lua, página Color → Workspace → Scripts). Rode
  `resolve_colorist.py instalar-menu --work "<pasta COR>"` — grava `CC_0/CC_1/CC_2` direto em
  `Fusion\Scripts\Color` com a configuração EMBUTIDA no script (o Lua do Resolve não enxergou
  `%APPDATA%\CinemaColorist`; só a pasta de trabalho é garantida). A pessoa clica no menu; Claude faz o
  plano entre os cliques e lê o log `<COR>\cinemacolorist_log.txt` (cada passo + erro com linha):
  1. menu `CC_1_Exportar_Frames` → gera `COR/shots.json` + `COR/frames/`
  2. Claude: `colorist.py plano --shots COR/shots.json --config COR/grade.json --out COR/plano`
  3. menu `CC_2_Aplicar_Plano` → lê `COR/plano/plan.lua`
  Para trocar de projeto, rode `instalar-menu --work` de novo com a nova pasta.
- Regras para os scripts Lua: **só ASCII** (acento quebra a leitura no Windows: "'=' expected near '???'");
  as listas da API trazem campos numéricos misturados — filtre `type(x) == "userdata"`.

## Log sem CST no modelo
Se o nó 02 do modelo ficou vazio e o material é Log, use no `grade.json`: `"source_log": "slog3"` +
`"resolve_cst": "lut"` — a skill converte os frames para analisar e põe no nó 02 de cada plano um LUT de
conversão (curva do fabricante + matriz de gamut → Rec.709, a mesma validada no CapCut). Para trocar depois
pelo CST nativo, basta substituir o conteúdo do nó 02. Planos Open Gate com barras pretas: a análise corta
as bordas sozinha.

## Comandos (Studio)
```
resolve_colorist.py status
resolve_colorist.py exportar --out COR [--tracks 1] [--template X.drx] [--sem-versao]
colorist.py plano --shots COR/shots.json --config COR/grade.json --out COR/plano
resolve_colorist.py aplicar --plan COR/plano/plan.json
```
- `exportar`: em cada plano cria a versão local "CinemaColorist" (a nota antiga continua na versão
  anterior: clique direito no clipe > Local Versions), aplica o modelo e exporta o frame do meio
  (já com o CST do modelo). Cenas vêm dos **marcadores da timeline** (nome = cena).
- `aplicar`: copia os LUTs para `C:\ProgramData\Blackmagic Design\DaVinci Resolve\Support\LUT\CinemaColorist\<projeto>`,
  atualiza a lista, grava CDL nos nós 03–09, LUTs no 11 e 12, cria **Color Group "CENA 01 - nome"**
  por cena e pinta os clipes por cena.

## Coerência entre planos e cenas
- Por construção, todos os planos de uma cena recebem os MESMOS valores nos nós 05–09/11/12 (look) e
  valores próprios em 03/04 (matching). Para mexer no look de uma cena: edite o `grade.json` e reaplique
  (ou ajuste à mão um plano e use Copy Grade / "Apply grade" nos outros da cena).
- **Shared Nodes** (opcional, manual): depois de aplicar, no plano âncora clique direito em 05, 11, 12 e
  13 > Save as Shared Node; nos outros planos da cena substitua pelos compartilhados. Não compartilhe 03,
  04 e 10 (exposição, balanço e pele variam por plano).
- **Color Groups**: a skill já agrupa por cena. O Post-Clip do grupo é o lugar ideal para retoques que
  valem para a cena inteira (ex.: um nó extra de "aquecer a cena").
- Matching fino: salve still do âncora (Grab Still), use Wipe/Split Screen e scopes lado a lado; mexa só
  em 03/04. Shot Match (clique direito > Shot Match to This Clip) é um bom ponto de partida em 03/04.
- Timeline > Timeline node graph (nível de timeline) = lugar de grão/halation globais e CST de saída.

## Alvos técnicos para conferir nos scopes
Pretos 0–5 IRE (0–3 para look de filme denso), pele 45–70 IRE, altas 90–95 IRE, nada acima de 100.
Vetorscópio: pele na skin tone line (~123°). Parade: neutros (paredes cinza, camisas brancas) alinhados.

## Limitações a dizer
API sem criação de nós, sem acesso a qualifiers/windows/curvas customizadas; scripting externo só no
Studio; Halation, Film Grain avançado e Motion Effects (NR) só no Studio. Modelo é obrigatório uma vez.
