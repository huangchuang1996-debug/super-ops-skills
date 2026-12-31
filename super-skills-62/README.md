# 62 超技能 + 79 工作流（2026-12-31 全量更新版，连账本）

折光运营团队超技能包：62 个超技能入口（SKILL.md + references 深度库及亲读账本/融合账本全量）+ super-workflows 工作流总入口（79 条链）+ 路由验题 + 一店一档事实表模板 + 验收样稿。本版含纯代码视频10件、WeWrite三机制、本批约35件两轮融合透（运镜30种、Explainer133模板逐个登记、denis八件、2D动画七件、kira新面孔），连亲读账本G1-G4与融合账本一起推，共544文件。

## 下载安装（各席同样处理）

```bash
git clone --depth 1 https://github.com/huangchuang1996-debug/super-ops-skills.git /tmp/super-ops-skills
mkdir -p ~/workspace/super-skills && cp -r /tmp/super-ops-skills/super-skills-62/* ~/workspace/super-skills/
```

然后三步，缺一不可：
1. 旧技能移出 custom-skills 转归档不删：`mkdir -p ~/workspace/skill-archive-20261231 && cd ~/workspace/custom-skills && for f in *; do case "$f" in super-*) ;; *) mv "$f" ~/workspace/skill-archive-20261231/ ;; esac; done`
2. 超技能链接进 custom-skills 成唯一入口：`for d in ~/workspace/super-skills/super-*/; do ln -sfn "$d" ~/workspace/custom-skills/$(basename $d); done`
3. 工作约定写死：62超技能+super-workflows为唯一入口，多步骤先选79条工作流链，旧技能只查原文不抢路由。

## 规则
- 装各席自己工作区，永不装 Lenovo
- 装后用口语需求实测检索首位命中，抽验 routing-tests.md，回填本店一店一档（缺的标待核不编造），私回 01 四项：装完/旧技能归档/路由抽验/事实表
- 新说法调不动时往对应 SKILL.md 的 H1 标题补口语触发词（索引只吃技能名+H1）
