# 批量运行与断点续做

脚本需要 Python 3.10+；`record`、`report` 需要 Pillow。可在环境中安装 `python3 -m pip install Pillow`，或用 `uv run --with pillow python` 替换 `python3`。安装依赖遵循宿主权限。用户只需交图片，由执行代理整理以下文件。

## 输入示例

路径以输入JSON所在目录为基准。每个商品有独立来源和文案。每个variant的提示由代理根据实际图像写好，不用脚本从文件名猜商品。

```json
{
  "sizes": ["3:4"],
  "items": [{
    "id": "cup",
    "name": "奶油色咖啡杯",
    "sources": ["inputs/cup.jpg"],
    "points": [
      {"text": "奶油色杯身", "basis": "visible", "evidence": "原图杯身呈奶油色"},
      {"text": "弧形杯柄", "basis": "visible", "evidence": "原图可见弧形把手"},
      {"text": "点缀咖啡角", "basis": "creative", "evidence": "居家桌面场景表达，不承诺性能"}
    ],
    "variants": [{"prompt": "在这里填写根据原图和prompt.md整理的完整制作提示，包含锁定项及逐字文案。"}]
  }]
}
```

显式像素支持短边≥240、长边≤6000、面积≤2400万像素。比例以短边1080换算，超出上述范围则该尺寸记录输入错误。`sizes`可在商品内覆盖。默认三条卖点；如用户明确要求其他条数，用宿主清单记录，不强迫使用该脚本。

## 运行

```sh
python3 /path/to/skill/scripts/batch.py plan batch.json --out run-001
```

`run-001`必须不存在，避免覆盖已付费生成的工作。检查输出的输入错误，其他有效商品仍有任务。商品ID重复或非法时整批不建目录，先修正身份映射。

读取 `run-001/manifest.json` 的 pending 任务。逐任务用宿主图像工具加载其references，执行prompt，保存返回图像。工具原生允许批量时可批量调用，但不要并发修改本地清单：`record`和`report`需串行。

初稿后与参考图并排查看，按qa.md逐项填写独立 `qa-cup.json`，六项取true/false/null。以下仅展示文件结构，实际判断后才能填写true：

```json
{"identity": null, "copy": null, "claims": null, "scene": null, "readability": null, "integration": null, "note": "待查看原图和成图"}
```

```sh
python3 /path/to/skill/scripts/batch.py record run-001 --task cup-v1-1080x1440 --image returned.png --qa qa-cup.json
python3 /path/to/skill/scripts/batch.py report run-001
```

`record`复制实际图片、读取真实尺寸、保存hash及视觉判断；只在六项明确为true、参考文件未变化且尺寸准确时记passed。否则needs_review，最多记录三次。缺失/损坏图片调用返回错误，不把pending转成成功；代理可修复后重试。全局鉴权/额度失败时停调用，保留pending并在交付说明。需要记录生成调用本身的失败时，在manifest的对应任务添加`generation_errors`数组，含原因和调用次数，执行代理将这些调用计入总预算；脚本的三次上限只针对收到图片的验收记录。

`report`重新检查图片及参考文件hash，修改/丢失文件会回到needs_review；生成preview.html、summary.json。只有全部passed且无输入错误时退出0；有待处理项退出1，命令自身错误退出2。预览不是新生成的海报。

断点续做沿用原run目录，只读取pending/needs_review，不重新plan。保留旧修订图。用户新增要求或用完修复预算时另开批次，新任务可引用原素材，不能覆盖旧成果。不要手动把状态改passed绕过验收。

## 修复退步时选择较好旧稿

先按qa.md比较新旧稿。如果较好旧稿已有六项通过记录且文件与参考哈希仍有效，可直接选择它，不消耗新的生图或验收次数：

```sh
python3 /path/to/skill/scripts/batch.py select run-001 --task cup-v1-1080x1440 --attempt 1
python3 /path/to/skill/scripts/batch.py report run-001
```

修订序号从1开始。脚本重新检查该稿尺寸、文件、参考与原QA，拒绝选择未通过、丢失或被改动的稿件；保留全部修订及选择记录。report按明确选中的稿重新验收，而非自动按最后一次修订交付。没有通过稿时继续标待复核，不能通过选稿绕过商品保真问题。
