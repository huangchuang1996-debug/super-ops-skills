# CinemaColorist — skill de color grading para o Claude Code

Um colorista de cinema dentro do Claude Code. Ele analisa o seu material e um frame de referência (de um filme,
vídeo ou foto), gera LUTs `.cube` com a assinatura daquele look e **colore o projeto cena a cena dentro do
próprio programa**: DaVinci Resolve, Adobe Premiere Pro ou CapCut.

- Lê scopes (waveform, parade, vetorscópio, linha de pele) e explica o que vê.
- Gera LUT a partir de referência pela **assinatura do look** (piso de preto, teto, croma, casts nos neutros,
  matiz por faixa), sem copiar o conteúdo da imagem — e mostra a tabela referência / alvo / resultado.
- Casa os planos de cada cena (exposição e balanço) e mantém um look coerente entre cenas.
- Converte Log (S-Log3, V-Log, C-Log3, LogC3, Apple Log, BMD Film) com a curva e a matriz de gamut da câmera,
  e vídeo HDR do iPhone (HLG) como o editor faz.
- Estrutura modular, uma função por nó/camada: exposição, balanço, contraste, sombras/meios/altas,
  saturação, HSL, look.

| Programa | O que a skill faz | Testado em |
|---|---|---|
| **DaVinci Resolve** | Árvore de 14 nós rotulados, valores CDL por nó, LUTs nos nós de HSL/look, conversão Log, grupos de cor por cena, versões locais (vários looks no mesmo projeto) | Resolve 20.3 **gratuito** (Windows) |
| **Premiere Pro** | Pilha de "Cor de Lumetri" nomeados por função em cada clipe, gravada direto no projeto (cópia), aberta automaticamente por um painel | Premiere Pro 2026 / 26.0.2 (Windows) |
| **CapCut** | LUT de correção em cada clipe + camadas de ajuste por função (contraste, sombras/meios/altas, saturação, HSL nativo, look), **uma por plano** para cada plano ser retocado sem afetar os outros; divide clipes com vários planos | CapCut 9.6 PC (Windows) |

macOS: os caminhos estão previstos no código, mas **não foi testado** no Mac.

## Requisitos

- [Claude Code](https://claude.com/claude-code)
- [uv](https://docs.astral.sh/uv/) — gerencia o Python e as dependências (numpy, pillow) da skill
- [ffmpeg](https://ffmpeg.org/) com `ffprobe` no PATH (no Windows: `winget install Gyan.FFmpeg`)
- O programa de edição que você for usar

## Instalação

```bash
git clone https://github.com/vitordomonte/cinema-colorist ~/.claude/skills/cinema-colorist
```
Pronto: na próxima conversa do Claude Code, peça algo como *"quero colorir meu vídeo no DaVinci com esse look"*
e mande a referência. A skill pergunta o programa, o material (Log? HDR?), a intenção e segue o fluxo.

## Como usar (resumo)

1. **Intake** — o Claude pergunta o programa e o contexto (material, entrega, referência, intenção).
2. **Análise** — da referência e do seu material, com imagem de scopes.
3. **Plano de cor** — look por cena + correção por plano, com prévia antes/depois de todos os planos.
4. **Aplicação no programa** — e você confere no próprio programa.

### DaVinci Resolve
- **Studio**: com *Preferences → System → General → External scripting: Local*, o Claude controla tudo.
- **Gratuito**: a automação roda por scripts no menu *Workspace → Scripts* (página Color): você clica em
  `CC_1_Exportar_Frames` e depois `CC_2_Aplicar_Plano`; o Claude faz o resto entre os cliques.
- O modelo de 14 nós já vem pronto em `assets/templates/`. Cada aplicação cria uma **versão local**
  ("CinemaColorist", "CinemaColorist 2"...), sem apagar a sua correção.

### Premiere Pro
- O Premiere 2026 só aceita painel **assinado**. Na primeira vez a skill pede permissão para baixar a ferramenta
  oficial da Adobe (ZXPSignCmd, do repositório `Adobe-CEP/CEP-Resources`), gera um certificado só seu (em
  `tools/`, fora do git) e instala o painel *Janela → Extensões → CinemaColorist*.
- Com o painel aberto, o Claude exporta, aplica e abre a versão colorida (uma **cópia** do projeto) sozinho.

### CapCut
- Feche o CapCut antes de aplicar (ele sobrescreve o rascunho aberto). A skill faz backup e tem `restaurar`.

## Avisos

- O LUT a partir de referência é uma **aproximação da assinatura cromática** — luz, lente e conteúdo da cena
  original não vêm no LUT. Confira sempre a prévia.
- Premiere e CapCut são automatizados pelo **formato interno** dos arquivos de projeto, que pode mudar em
  versões futuras. A skill sempre trabalha numa cópia (Premiere) ou com backup (CapCut).
- Nomes de programas são citados apenas para indicar compatibilidade; a skill não é afiliada à Blackmagic Design,
  Adobe ou ByteDance.

## Estrutura

```
SKILL.md                    instruções do colorista para o Claude
references/                 guias por programa, ciência/psicologia da cor, leitura de referência
scripts/colorist.py         análise, LUT por referência, plano cena a cena
scripts/resolve/            ponte Python (Studio) + scripts Lua do menu (gratuito)
scripts/premiere/           painel CEP, gerador de .prproj, instalador/assinador
scripts/capcut/             leitura e escrita do rascunho do CapCut
assets/looks/               10 looks prontos (teal & orange, noturno, pastel, bleach bypass...)
assets/templates/           modelo de 14 nós do DaVinci (.drx)
```

## Licença

MIT — veja [LICENSE](LICENSE).
