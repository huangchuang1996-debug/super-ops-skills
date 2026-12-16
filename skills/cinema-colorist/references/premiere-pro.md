# Adobe Premiere Pro — grading automático (sem etapa manual de cor)

Validado no Premiere Pro 2026 (26.0.2, Windows, interface em PT-BR) com 7 planos Sony S-Log3.

## Como funciona
O Premiere 2026 NÃO deixa script adicionar efeito (QE `addVideoEffect` → false) nem apontar LUT. Então:
1. **Painel CinemaColorist** (CEP) em **modo automático**: com o painel aberto, ele lê `<COR>/_cc_cmd.txt` a cada
   1,5 s e executa só ações de uma LISTA FECHADA (`exportar, salvar, info, abrir_cor, verificar, recarregar,
   reabrir, estudo, diagnostico, aplicar`) — nunca código arbitrário (a versão que executava qualquer .jsx foi
   bloqueada pela proteção do ambiente, com razão). Resposta em `<COR>/_cc_out.txt`.
2. **A cor é gravada no arquivo do projeto** (`.prproj` = XML gzip) por `premiere_prproj.py`: clona um Lumetri da
   biblioteca do próprio Premiere (`LocalizedPresets\en_US\Effect Presets\Lumetri Presets.prfpset`, preset 319 =
   só Input LUT), esvazia o Blob interno (o Premiere reconstrói dos parâmetros), aponta o **Input LUT** (parâmetro 4
   = caminho UTF-16 + nulo, base64; parâmetro 6 = seletor, 1 = personalizado) e nomeia cada instância. Grava numa
   CÓPIA (`<COR>/teste_premiere_cor.prproj`); o original não é tocado.
3. O painel abre a cópia (`abrir_cor`) e confere (`verificar`).

Pilha por clipe (equivalente aos nós do Resolve), cada um um "Cor de Lumetri" com seu LUT e sliders livres:
`CC 1 CORRECAO` (Log→709 + exposição + balanço do plano = LUT NORM) · `CC 2 CONTRASTE` · `CC 3 SOMBRAS-MEIOS-ALTAS` ·
`CC 4 SATURACAO` · `CC 5 HSL` · `CC 6 LOOK` (curva). Modo `simples`: CORRECAO + LOOK (LUT FULL).
O Log é convertido dentro do LUT NORM: NÃO use "Interpretar gravação"/override de Log junto (converteria 2x).

## Instalação (uma vez, com OK da pessoa)
- O Premiere 2026 **ignora o PlayerDebugMode** e recusa painel não assinado ("Signature verification failed" em
  `%TEMP%\CEP12-PPRO.log`). Precisa assinar: baixar (com OK) o **ZXPSignCmd.exe** oficial —
  `github.com/Adobe-CEP/CEP-Resources`, `ZXPSignCMD/4.1.103/win64/ZXPSignCmd.exe` (5,5 MB) — para `<skill>/tools/`.
  Sem `-tsa` (o servidor de timestamp derruba a ferramenta). Certificado autoassinado e senha ficam em `tools/`.
- Rodar FORA do sandbox (pasta nova em AppData pode ficar invisível para o programa):
  `uv run --project "$SK" python "$SK/scripts/premiere/premiere_colorist.py" instalar --assinar`
- A pessoa abre Janela → Extensões → CinemaColorist e põe a pasta de trabalho no campo (fica salvo).
- Atualizações do script: `instalar --assinar` + `acao recarregar` (sem reabrir nada). Só a 1ª instalação e
  mudanças no próprio `ccPoll` exigem fechar/reabrir o painel.
- Arquivos do painel e do .jsx: **só ASCII** (acentos como `\uXXXX` no JS, entidades `&#x..;` no HTML).

## Fluxo (Claude faz tudo; a pessoa só deixa o Premiere com o painel aberto)
```
X="$SK/scripts/premiere/premiere_colorist.py"
uv run --project "$SK" python "$X" acao exportar --work "<COR>"        # planos da sequência ativa -> shots.json
uv run --project "$SK" python "$SK/scripts/colorist.py" frames --shots "<COR>/shots.json"
# grade.json com "nle": "premiere", "source_log": "slog3" (ou none) -> plano + prévia (conferir!)
uv run --project "$SK" python "$SK/scripts/colorist.py" plano --shots "<COR>/shots.json" --config "<COR>/grade.json" --out "<COR>/plano"
uv run --project "$SK" python "$X" acao salvar --work "<COR>"          # projeto sem nome -> salva em <COR>
uv run --project "$SK" python "$SK/scripts/premiere/premiere_prproj.py" aplicar \
       --projeto "<caminho do .prproj que o 'info' devolveu>" --plan "<COR>/plano/plan.json" --out "<COR>/teste_premiere_cor.prproj"
uv run --project "$SK" python "$X" acao abrir_cor --work "<COR>"
uv run --project "$SK" python "$X" acao verificar --work "<COR>"       # lista os efeitos de cada clipe
```
`info` devolve o caminho do projeto aberto. O `uid` exportado é o nodeId do clipe em hexadecimal = `<ID>` decimal do
`VideoClipTrackItem` no XML — é assim que cada plano encontra sua cadeia de efeitos.
A API não lê se o LUT carregou: peça para a pessoa olhar o Program Monitor da cópia (ou exporte um frame).

## Limitações a dizer
Depende de CEP/ExtendScript (a Adobe migra para UXP; versões futuras podem mudar), do formato interno do .prproj
e da biblioteca de presets do Premiere instalado (caminho do .prfpset muda com a versão). Os LUTs são lidos do
caminho absoluto em `<COR>/plano/luts` — não mova a pasta. Lumetri não tem node graph real: a pilha de
instâncias nomeadas faz esse papel. Scopes básicos; para material Log crítico o Resolve é mais preciso.
