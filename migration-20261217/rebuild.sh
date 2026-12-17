#!/usr/bin/env bash
# GPT 迁移包重建脚本（2026-12-17 盘点口径）
# 幂等：可重复执行；已存在的目录/venv/链接只复用或补齐，不删除、不覆盖真实目录。
# 做：建目录 -> 按清单装 pip/npm 依赖 -> 重建 kavi-all-workbench 索引 -> 冒烟验证。
# 不做（只提示）：apt/sudo、模型下载、任何登录/密钥/账号连接、发布、付费。
# 注意：超级大脑 brain/ 按用户决定整目录排除、不在本包内；本脚本不建 brain、
#       不重建 brain 索引。技能引用 ~/workspace/brain/... 时为可选缺失，跳过即可。
#
# 用法:
#   bash rebuild.sh                  默认全流程
#   bash rebuild.sh --dry-run        只打印将执行的步骤
#   bash rebuild.sh --skip-install   跳过 pip/npm 安装（只建目录+索引+冒烟）
#   bash rebuild.sh --with-lastmile  额外重建 lastmile-tools venv（109 包，含 rembg）
set -u

DRY_RUN=0
SKIP_INSTALL=0
WITH_LASTMILE=0
for arg in "$@"; do
  case "$arg" in
    --dry-run) DRY_RUN=1 ;;
    --skip-install) SKIP_INSTALL=1 ;;
    --with-lastmile) WITH_LASTMILE=1 ;;
    -h|--help) sed -n '2,16p' "$0"; exit 0 ;;
    *) echo "未知参数: $arg（--dry-run / --skip-install / --with-lastmile）" >&2; exit 2 ;;
  esac
done

WS="$HOME/workspace"
SKILLS="$WS/custom-skills"
KAW="$SKILLS/kavi-all-workbench"
AUDIT="$WS/workflow-node-audit-20261216"
TOOLCHAIN="$AUDIT/lastmile-wave1/_toolchain"
MEDIA="$WS/media-production-runtime"
DR1217="$MEDIA/runtime/dr1217"
FOOTAGE="$WS/pipelines/video/footage-edit"
FAILURES=()

say()  { printf '\n== %s\n' "$*"; }
warn() { printf '  [警告] %s\n' "$*"; }
fail() { printf '  [失败] %s\n' "$*"; FAILURES+=("$*"); }
run() {
  if [ "$DRY_RUN" = 1 ]; then printf '  [dry-run] %s\n' "$*"; return 0; fi
  "$@"
}

# ---------------------------------------------------------------- 建目录
say "1/5 建目录（幂等）"
for d in \
  "$WS/custom-skills" "$WS/custom-connectors" "$HOME/memory" \
  "$AUDIT" "$MEDIA" "$WS/pipelines" "$WS/character-library" \
  "$DR1217/models/faster-whisper-small" "$DR1217/models/piper" \
  "$AUDIT/lastmile-wave2/B/models" \
  "$WS/your_files/gpt-migration-20261217"
do
  run mkdir -p "$d" || fail "建目录失败: $d"
done
# brain/ 故意不建：未包含，见文首说明。

# ---------------------------------------------------------------- 环境检查（只提示）
say "2/5 系统环境检查（缺件只提示，不自动 sudo/apt）"
for cmd in python3 node npm ffmpeg git curl jq rsync unzip; do
  if command -v "$cmd" >/dev/null 2>&1; then
    printf '  ok   %s %s\n' "$cmd" "$($cmd --version 2>/dev/null | head -n1)"
  else
    warn "缺 $cmd，人工安装: sudo apt install -y python3 python3-pip python3-venv nodejs ffmpeg git curl jq build-essential cmake sqlite3 rsync zip unzip fonts-noto-cjk libgl1"
  fi
done
python3 -c 'import venv' 2>/dev/null || warn "python3 venv 模块不可用，人工安装: sudo apt install -y python3-venv"

# ---------------------------------------------------------------- pip 依赖
# 清单口径: dependencies.md §4。dr1217 优先用随包 pip-freeze.txt；
# footage-edit 优先用目录内 requirements.txt，否则用下方内嵌 §4.2 全量 freeze；
# lastmile-tools 用内嵌 §4.4 全量 freeze（--with-lastmile 才装）。
# 各 venv 分别装、勿混装；单个包失败记录后继续，不整表降版。

FOOTAGE_REQS='aiohappyeyeballs==2.7.1
aiohttp==3.14.5
aiosignal==1.4.0
anyio==4.16.0
attrs==26.1.0
av==19.1.0
certifi==2026.11.20
click==8.5.1
ctranslate2==4.9.3
edge-tts==7.4.2
faster-whisper==1.2.1
filelock==4.6.1
flatbuffers==26.12.11
fsspec==2026.9.0
h11==0.16.0
hf-xet==1.8.2
httpcore2==2.18.1
httpx2==2.18.1
huggingface_hub==2.7.0
idna==3.22
multidict==7.3.0
numpy==2.5.5
onnxruntime==1.32.0
packaging==26.4
propcache==0.5.4
protobuf==7.37.0
PyYAML==6.0.5
tabulate==0.10.0
tokenizers==0.23.3
tqdm==4.70.2
truststore==0.10.5
typing_extensions==4.16.0
yarl==1.25.1'

LASTMILE_REQS='aiohappyeyeballs==2.7.1
aiohttp==3.14.5
aiosignal==1.4.0
annotated-doc==0.0.7
annotated-types==0.8.0
anyio==4.16.0
asyncer==0.0.12
attrs==26.1.0
av==15.1.0
brotli==1.2.1
certifi==2026.11.20
cffi==2.1.1
charset-normalizer==3.5.3
click==8.5.1
cloudpickle==3.1.3
ctranslate2==4.9.3
decorator==5.3.2
edge-tts==7.4.2
fastapi==0.168.1
faster-whisper==1.2.1
filelock==4.6.1
filetype==1.2.0
flatbuffers==26.12.11
frozenlist==1.8.0
fsspec==2026.9.0
gradio==6.33.1
gradio_client==2.7.2
groovy==0.1.2
h11==0.16.0
hf-gradio==0.4.1
hf-xet==1.8.2
httpcore==1.0.9
httpcore2==2.18.1
httpx==0.29.0
httpx2==2.18.1
huggingface_hub==2.7.0
idna==3.22
ImageIO==2.38.2
Jinja2==3.1.6
joblib==1.6.0
jsonschema==4.26.0
jsonschema-specifications==2025.9.1
lazy-loader==0.6
librosa==1.0.1
llvmlite==0.50.0
markdown-it-py==4.4.0
MarkupSafe==3.0.4
mdurl==0.1.2
meteorjson==3.13.0
msgpack==1.2.4
multidict==7.3.0
narwhals==2.31.0
networkx==3.7
numba==0.68.1
numpy==2.5.5
onnxruntime==1.32.0
opencv-python-headless==5.1.0.95
opentelemetry-api==1.46.1
packaging==26.4
pandas==3.1.2
pillow==13.0.0
platformdirs==4.15.1
pooch==1.9.0
propcache==0.5.4
protobuf==7.37.0
pycparser==3.12
pydantic==2.14.4
pydantic_core==2.50.5
pydub==0.25.1
Pygments==2.21.0
pyjianyingdraft==0.3.1
PyMatting==1.1.16
pymediainfo==7.0.1
python-dateutil==4.0.0
python-multipart==0.0.34
pytz==2026.6
PyYAML==6.0.5
referencing==0.37.0
rembg==2.0.93
requests==2.34.2
rich==15.0.0
rpds-py==2026.9.1
safehttpx==0.1.8
scikit-image==0.26.0
scikit-learn==1.10.0
scipy==1.18.1
semantic-version==2.10.0
shellingham==1.5.4
sniffio==1.3.1
soundfile==0.14.0
soxr==1.2.0
starlette==1.10.0
tabulate==0.10.0
threadpoolctl==3.8.0
tifffile==2026.12.12
tokenizers==0.23.3
tomlkit==0.14.0
tqdm==4.70.2
truststore==0.10.5
typer==0.29.3
typing_extensions==4.16.0
typing-inspection==0.4.5
tzdata==2026.6
urllib3==2.8.1
uv==0.13.16
uvicorn==0.40.0
watchdog==6.0.0
yarl==1.25.1'

# $1=venv路径 $2=名称 $3=清单文件(可空) $4=内嵌清单(可空)
setup_venv() {
  local venv="$1" name="$2" reqfile="${3:-}" embedded="${4:-}"
  if [ ! -x "$venv/bin/python" ]; then
    run python3 -m venv "$venv" || { fail "$name venv 创建失败: $venv"; return; }
  else
    printf '  复用已有 venv: %s\n' "$venv"
  fi
  if [ "$DRY_RUN" = 1 ]; then
    printf '  [dry-run] %s/bin/pip install -r <%s 清单>\n' "$venv" "$name"; return
  fi
  local tmp=""
  if [ -n "$reqfile" ] && [ -f "$reqfile" ]; then
    printf '  %s 按清单文件安装: %s\n' "$name" "$reqfile"
  elif [ -n "$embedded" ]; then
    tmp="$(mktemp)"; printf '%s\n' "$embedded" > "$tmp"; reqfile="$tmp"
    printf '  %s 按内嵌 freeze 清单安装\n' "$name"
  else
    fail "$name 无可用依赖清单（文件缺失且无内嵌）"; return
  fi
  # 先整表装；失败则逐包重试，成功的留下、失败的记清单（幂等补装）
  if ! "$venv/bin/pip" install -r "$reqfile"; then
    warn "$name 整表安装未全成功，逐包重试补装"
    while IFS= read -r pkg; do
      case "$pkg" in ''|'#'*) continue ;; esac
      "$venv/bin/pip" install "$pkg" >/dev/null 2>&1 || fail "$name 包安装失败: $pkg"
    done < "$reqfile"
  fi
  [ -n "$tmp" ] && rm -f "$tmp"
}

say "3/5 安装依赖（pip venv + npm toolchain）"
if [ "$SKIP_INSTALL" = 1 ]; then
  echo "  --skip-install：跳过 pip/npm 安装"
else
  setup_venv "$DR1217/venv" "dr1217" "$DR1217/pip-freeze.txt" ""
  setup_venv "$FOOTAGE/.venv" "footage-edit" "$FOOTAGE/requirements.txt" "$FOOTAGE_REQS"
  if [ "$WITH_LASTMILE" = 1 ]; then
    setup_venv "$WS/lastmile-tools/venv" "lastmile-tools" "" "$LASTMILE_REQS"
  else
    echo "  lastmile-tools venv 未装（需要 rembg 时加 --with-lastmile）"
  fi

  # npm：有 package-lock 用 ci（可复现），否则 install；目录缺失只警告
  for dir in "$TOOLCHAIN" "$AUDIT/lastmile-wave2/C/runtime" "$MEDIA/v1/tools/hyperframes"; do
    if [ -f "$dir/package.json" ]; then
      if [ -f "$dir/package-lock.json" ]; then
        run npm --prefix "$dir" ci || fail "npm ci 失败: $dir"
      else
        run npm --prefix "$dir" install || fail "npm install 失败: $dir"
      fi
    else
      warn "无 package.json，跳过 npm: $dir"
    fi
  done
fi

# 12 处技能 node_modules 链接 -> toolchain（缺失/断链才重挂，不覆盖真实目录）
say "重挂技能 node_modules 链接（12 处 -> toolchain）"
if [ -d "$TOOLCHAIN/node_modules" ] || [ "$DRY_RUN" = 1 ]; then
  for rel in guizang-ppt-skill moodreel huashu-design take-one bang-motion \
             design-taste blog-illustration raster-to-svg video-analyze \
             every-frame-is-code/render editable-design/font-kit editable-design/scripts; do
    link="$SKILLS/$rel/node_modules"
    if [ -L "$link" ] && [ -e "$link" ]; then
      printf '  ok   %s\n' "$rel"
    elif [ -e "$link" ] && [ ! -L "$link" ]; then
      warn "$rel/node_modules 是真实目录，不覆盖"
    elif [ -d "$SKILLS/$rel" ]; then
      run ln -sfn "$TOOLCHAIN/node_modules" "$link" && printf '  已挂 %s\n' "$rel" \
        || fail "链接失败: $link"
    else
      warn "技能目录不存在，跳过: $rel"
    fi
  done
else
  warn "toolchain/node_modules 不存在（先完成 npm ci），12 处链接暂无法重挂"
fi

# ---------------------------------------------------------------- 重建索引
say "4/5 重建 kavi-all-workbench 索引"
if [ -f "$KAW/scripts/rebuild_index.py" ]; then
  run python3 "$KAW/scripts/rebuild_index.py" || fail "rebuild_index.py 失败"
  run python3 "$KAW/scripts/build_routing.py" || fail "build_routing.py 失败"
  if [ -f "$KAW/scripts/cm16_build_index.py" ]; then
    run python3 "$KAW/scripts/cm16_build_index.py" || warn "cm16_build_index.py 失败（非阻断，人工核）"
  fi
else
  fail "找不到 $KAW/scripts/rebuild_index.py：确认 custom-skills 已放到 ~/workspace/custom-skills/（勿多套一层）"
fi
# brain 索引故意不重建：brain 未包含（用户决定）。

# ---------------------------------------------------------------- 冒烟验证
say "5/5 冒烟验证"
if [ -f "$KAW/catalog/stats.json" ]; then
  printf '  stats.json: %s\n' "$(head -c 200 "$KAW/catalog/stats.json" | tr '\n' ' ')"
else
  warn "无 catalog/stats.json（索引未重建成功？）"
fi

ROUTE_SENTENCES=(
  "给我做个草莓拿破仑新品海报，要高级感，套图多尺寸"
  "做一篇小红书，推草莓拿破仑，要能收藏的那种"
  "照着原片复刻双人舞，指定两位真人，动作音乐别变"
  "做一条 30 秒 AI 短剧，女主在江南餐厅重逢前任，要反转"
  "实拍视频去气口、加字幕、响度统一，剪成能发的"
  "五家店最近生意咋样，哪家有问题，说人话"
  "做一份门店季度汇报 PPT，要有大纲和数据页"
  "给云间创拓做个官网首页，图片为主、要正式"
  "这段文案 AI 味太重，改口语一点但别改事实"
  "这个接口重复提交会不会重复下单，帮我核幂等"
)
if [ -f "$KAW/scripts/search_catalog.py" ]; then
  i=0
  for s in "${ROUTE_SENTENCES[@]}"; do
    i=$((i+1))
    printf '\n  -- 路由 %s/10: %s\n' "$i" "$s"
    if [ "$DRY_RUN" = 1 ]; then
      printf '  [dry-run] python3 %s/scripts/search_catalog.py --route "%s"\n' "$KAW" "$s"
    else
      python3 "$KAW/scripts/search_catalog.py" --route "$s" 2>&1 | head -n 15 \
        || fail "路由冒烟失败: $s"
    fi
  done
  echo "  （人工核对每句主链，期望表见 README §7.1；只列名不算通过）"
fi

for venv in "$DR1217/venv" "$FOOTAGE/.venv"; do
  if [ -x "$venv/bin/python" ] && [ "$DRY_RUN" = 0 ]; then
    if "$venv/bin/python" -c 'import faster_whisper, onnxruntime' 2>/dev/null; then
      printf '  ok   import faster_whisper, onnxruntime @ %s\n' "$venv"
    else
      warn "venv 关键包 import 失败: $venv（看上方安装失败清单）"
    fi
  fi
done

for entry in \
  "$WS/pipelines/image-copy/scripts/run_all.py" \
  "$WS/pipelines/video/dish-ad/run.py" \
  "$WS/pipelines/video/replica/pipeline.py" \
  "$WS/pipelines/video/short-drama/build.py" \
  "$FOOTAGE/pipeline.py" \
  "$AUDIT/polish2-acceptance/final1-replica/run_pipeline.py" \
  "$MEDIA/releases/DR-1217/CreativeDR/START_HERE.md" \
  "$HOME/MEMORY.md" "$HOME/memory"
do
  [ -e "$entry" ] && printf '  ok   入口存在: %s\n' "$entry" \
                  || warn "入口缺失（包未放全？）: $entry"
done

# ---------------------------------------------------------------- 人工步骤提示
cat <<'EOF'

== 需人工完成（脚本不自动执行）
  1. 模型下载（约 870 MiB 起）：faster-whisper-small 464 MiB -> media-production-runtime/runtime/dr1217/models/faster-whisper-small/
     Piper zh_CN-huayan-medium 61 MiB -> .../models/piper/（音色许可待核，商用前查）
     ISNet 171 MiB + U2Net 168 MiB -> workflow-node-audit-20261216/lastmile-wave2/B/models/
     下载后按 runtime/dr1217/runtime-receipt.json 校验 sha256，并把 config.json 的绝对路径改到新家目录。
  2. 账号重连：Gmail/GitHub/Slack/飞书/抖音来客/美团经营宝/社媒/即梦/LibTV/钱包等全部在新账号走官方流程；
     不要拷贝旧机 .env/cookie/token。五店同步已删、不恢复。详见 README §8。
  3. brain/ 未包含（用户决定整目录排除）：技能引用 ~/workspace/brain/... 为可选缺失，跳过即可，不要自行重建。
  4. character-library 的 zip 与目录校验一致前不要删任何一份。
EOF

if [ "${#FAILURES[@]}" -gt 0 ]; then
  printf '\n== 完成，但有 %s 项失败（修复后重跑本脚本即可，幂等）:\n' "${#FAILURES[@]}"
  printf '  - %s\n' "${FAILURES[@]}"
  exit 1
fi
echo
echo "== 完成：无失败项。下一步按 README §7 人工核路由主链、§5 下模型、§8 重连账号。"
