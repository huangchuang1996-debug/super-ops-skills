#!/usr/bin/env python3
"""只读检索 Kavi 全技能目录。默认只查已安装索引；--all 查 8,960 条全量登记。

用法:
  search_catalog.py 微距 横移
  search_catalog.py --all --status 仅检索 动作迁移
  search_catalog.py --limit 5 海报 价格
  search_catalog.py --route 按原片复刻双人舞，指定两位真人
不联网、不执行目录里的任何条目；仅检索条目只是线索，未读未装。
"""
import argparse
import csv
import json
import os
import re
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


# 轻量方法索引：参考方法，非已装技能，不伪造技能条目（2026-12-15）
METHOD_INDEX = {
    "brand-web-motion": "方法6 Motionsites-AI/claude-skill（参考，非已装）：仅品牌网页动效，检移动端与减弱动态静态等效",
    "optical-poster": "方法7 MrLarus 2132579064573804724（参考，非已装）：仅品牌海报选择性虚化/颗粒/折射，保护商品文字标志",
    "muse-cases": "方法3 museaigen/awesome-muse-prompts（参考，非已装，缺案例才按主题索引不批量加载）：github.com/museaigen/awesome-muse-prompts/blob/main/topics/dance-choreography.md | selfie-vlog-video.md | fashion-closeup-video.md",
}


# MU1216 资源按需选择：每类1-2项，运行时读真实SKILL.md内容，不只列名称
RESOURCE_MAP = {
    "media-replica": [("表演", "media-dance-choreography", "本镜动作时序"), ("动作证据", "media-motion-reference", "原片动作能否沿用/双输入核查"), ("定妆", "character-consistency", "角色身份参考"), ("连续性", "character-continuity", "跨镜漂移审计")],
    "video-film": [("导演", "video-prompt-director", "分镜与参考映射"), ("提示词", "muse-video-prompt-skill", "Muse原生分段与抽帧验证"), ("表演", "emotion-performance-director", "眼神微表情可见变化")],
    "ai-short-drama": [("定妆", "character-anchor", "人物锚点库"), ("连续性", "ai-long-video-continuity", "台账/接缝/漂移")],
    "product-replacement": [("产品保真", "reference_faithful_short_video", "原菜品盘子不变的镜头"), ("产品保真", "reference_faithful_still_image", "首帧/静帧双锁")],
    "footage-edit": [("剪辑", "subtitle-tools", "字幕文件校验与修正"), ("剪辑", "ffmpeg-skill", "字幕烧录/封装与技术校验")],
    "cine-motion-preview": [("姿势白模", "cine-motion-workbench", "motion-v1白模预演"), ("动作证据", "media-motion-reference", "动作数据来源核查")],
    "poster-image": [("产品保真", "reference_faithful_still_image", "商品文字标志保护")],
    "website-design": [("界面设计", "frontend-design", "首屏层级与小屏可达"), ("界面评审", "ui-ux-pro-max", "界面评审")],
    "xhs-carousel": [("标题策划", "hook-writer", "标题钩子"), ("图文结构", "xhs-visual-director", "图文结构")],
    "store-dashboard": [("数据对账", "method:metric-reconciliation", "差额优先：口径/粒度/时区/退款对齐"), ("数据核对", "five_store_weekly_comparison", "门店口径与周期对照")],
    "ppt-plan": [("演示结构", "ppt-master", "演示结构"), ("大纲叙事", "content-strategy", "大纲叙事")],
    "engineering": [("工程可靠性", "reliability-validity-testing", "幂等与可靠性验证"), ("故障回退", "runbook-writer", "故障与回退记录")],
    "copy-deai": [("文案编辑", "humanizer-zh", "口语化且保事实"), ("局部改稿", "copy-editing", "局部改稿")],
    "research-teardown": [("证据核查", "fact-checker", "原始证据追溯"), ("原帖核读", "x-post-reader", "原帖核读")],
    "store-data-qa": [("数据对账", "method:metric-reconciliation", "差额优先对账"), ("数据核对", "five_store_weekly_comparison", "门店数据口径")],
}

def selected_resources(main, query=""):
    # MU1216C: 从技能正文(非description)提取与当前镜头相关的一条具体方法,标行号;无相关行报缺
    status = {}
    inst = os.path.join(BASE, "catalog", "installed.tsv")
    if os.path.exists(inst):
        for r in load(inst):
            status[r.get("dir") or r.get("name")] = r.get("status", "")
    terms = [t for t in ("背身","背对","朝镜头","转正","回正","转背","相向","导演稿","双人","舞","揭","贴纸","前盘","后盘","原盘","原菜","菜品","盘子","字幕","复刻","原片","动作","重心","脚步","身份","服装","衣服","脸","遮挡","交换","站位","骨架","白模","预演","漂移","接缝","尾帧","规格","锁定","不变","校验","检查","核对","标题","小红书","看板","销售额","口径","周期","大纲","单测","重复提交","幂等","口语","数字","出处","转载","首屏","小屏","证据","来源") if t in query]
    syn = {"转正": ["回正", "面向镜头"], "背身": ["背对", "转背"], "导演稿": ["动作", "结束姿势"], "揭": ["揭起", "锁定"], "贴纸": ["整体", "锁定"]}
    for k, vs in syn.items():
        if k in query:
            terms += [v for v in vs if v not in terms]
    # MU1216D 岗位中英文同义词(大小写归一后匹配,不写死行号)
    ROLE_TERMS = {
        "定妆": ["identity","facial","face","hairstyle","clothing","outfit","wardrobe","role line","character sheet","full body","rear","master image","approved","脸","服装","身份","定妆","背面","全身"],
        "连续性": ["identity","face blending","left","right","position","wardrobe","occlusion","swap","drift","canon","master","左右","站位","遮挡","交换","衣服","脸","漂移","同源"],
        "姿势白模": ["yaw","joints","skeleton","preview","motion-v1","blender","骨架","白模","预演","同源","独立","关节"],
        "动作证据": ["yaw","joints","motion","轨迹","动作","同源","独立","参考"],
        "表演": ["action","foot","weight","gaze","expression","动作","重心","脚步","眼神","结束姿势"],
        "产品保真": ["lock","unchanged","product","dish","plate","锁定","不变","盘","菜","整体","静止"],
        "剪辑": ["subtitle","cue","timing","check","字幕","校验","时间","口径","周期","缺失","零","idempot","duplicate","数字","事实","口语","windows","days","compare","test","submit","source","evidence"],
        "导演": ["prompt","shot","camera","reference","镜头","参考","分镜","标题","hook","大纲","outline","首屏","小屏","mobile","证据","source","出处","presentation","deck","structure","claim","original","authoritative","verify","factual"],
        "提示词": ["prompt","shot","frame","镜头","分段","抽帧"],
    }
    out = []
    resources = list(RESOURCE_MAP.get(main, []))
    simulate_missing = [x for x in os.environ.get("CM16_SIMULATE_MISSING", "").split(",") if x]
    # 12条补位表真实触发：主用缺失(文件不存在或内存模拟)时取 overlay 补位
    assoc_path = os.path.join(BASE, "cm16", "chain-associations.tsv")
    overlay = []
    if os.path.exists(assoc_path):
        for r in load(assoc_path):
            if r.get("chain_id") == main:
                overlay = [x for x in (r.get("backup_overlay_existing_skills") or "").split(",") if x]
    expanded = []
    for cat, name, use in resources:
        real_missing = (not name.startswith("method:")) and not os.path.exists(
            os.path.join(os.path.dirname(BASE), name, "SKILL.md"))
        if name in simulate_missing or real_missing:
            flag = "内存模拟缺项" if name in simulate_missing else "实缺"
            expanded.append((cat, name, use + f" [{flag}]"))
            for b in overlay:
                if b == name:
                    continue
                if os.path.exists(os.path.join(os.path.dirname(BASE), b, "SKILL.md")):
                    expanded.append(("补位触发", b, f"主用缺失时 overlay 补位（{flag}）"))
                    break
        else:
            expanded.append((cat, name, use))
    resources = expanded
    for cat, name, use in resources:
        if name.startswith("method:"):
            mname = name.split(":", 1)[1]
            path = os.path.join(os.path.dirname(BASE), "codex-workbench", "methods", mname + ".md")
            if not os.path.exists(path):
                out.append(f"[{cat}] {mname} | 缺资源: 方法文件不存在 | 用于:{use}")
                continue
            lines = open(path, encoding="utf-8", errors="ignore").read().splitlines()
            picked = [l.strip() for l in lines if any(w in l for w in ("口径", "粒度", "时区", "退款", "分歧", "对账"))][:2]
            out.append(f"[{cat}] {mname} | 出处:codex-workbench/methods/{mname}.md | 用于:{use} | 采用:{' '.join(picked)[:200]}")
            continue
        path = os.path.join(os.path.dirname(BASE), name, "SKILL.md")
        if not os.path.exists(path):
            out.append(f"[{cat}] {name} | 缺资源: 入口文件不存在 | 用于:{use}")
            continue
        lines = open(path, encoding="utf-8", errors="ignore").read().splitlines()
        best = None
        role_terms = ROLE_TERMS.get(cat, [])
        for i, line in enumerate(lines, 1):
            s = line.strip()
            low = s.lower()
            if i <= 4 or not s or s.startswith(("#", "name:", "description:", "---", "<")) or len(s) < 12:
                continue
            if any(k in low for k in ("search_catalog", "--route", "先运行", "不得未查", "python3", "scripts/")):
                continue  # 过滤仅教调用的段落
            score = sum(2 for term in terms if term.lower() in low)
            score += sum(2 for term in role_terms if term.lower() in low)
            if any(k in query for k in ("遮挡", "交换")):
                score += sum(6 for term in ("face blending", "left", "right", "occlusion", "position") if term in low)
            if any(k in query for k in ("衣服", "脸")):
                score += sum(4 for term in ("wardrobe", "facial", "face", "clothing", "outfit") if term in low)
            if any(k in low for k in ("先", "必须", "不要", "只", "核", "检查", "锁定", "保留", "never", "must", "verify", "keep")):
                score += 1
            if score >= 3 and (best is None or score > best[0]):
                best = (score, i, s)
        if best is None:
            out.append(f"[{cat}] {name} | 状态:{status.get(name,'未登记')} | 出处:custom-skills/{name}/SKILL.md | 用于:{use} | 缺:正文未读到与当前镜头相关的方法")
        else:
            out.append(f"[{cat}] {name} | 状态:{status.get(name,'未登记')} | 出处:custom-skills/{name}/SKILL.md:L{best[1]} | 用于:{use} | 采用动作:{best[2][:170]}")
    return out



# ---- CM16.1: 交付物/限制优先的普通话信号 + cm16 数据资源选择 ----
# 信号按交付物名词与限制词给分，不按题号；硬规则（MU1216D）在 route() 中仍优先。
DELIVERABLE_SIGNALS = {
    "media-replica": [("原片",3),("复刻",3),("转背",2),("换位",2),("背对镜头",2),("照着跳",3),("脸不一样",2),("换脸",2)],
    "cine-motion-preview": [("白模",3),("预演",2),("骨架",2),("motion-v1",3),("导演台",3)],
    "ai-short-drama": [("尾帧",3),("续拍",3),("接戏",2),("定妆",2),("分段",1),("拼接",1),("闭眼",1)],
    "footage-edit": [("字幕",3),("剪辑",2),("粗剪",2),("时间码",2)],
    "product-replacement": [("换产品",3),("只换",2),("换品",3),("包装字",2),("玻璃瓶",1),("保留镜头",2)],
    "poster-image": [("海报",3),("色板",3),("水粉",2),("配色",2),("作图",2),("封面图",2)],
    "xhs-carousel": [("小红书",3),("三张图",1),("标题",1),("笔记",2),("图文",2)],
    "store-dashboard": [("看板",3),("对不上",2),("销售额",1),("口径",2),("周期",1)],
    "store-data-qa": [("周报",3),("门店数据",2),("核销",1),("差额",3),("对不上",2),("收款",1)],
    "website-design": [("官网",3),("首屏",2),("小屏",2),("点不到",2),("网页",2),("网站",2),("落地页",2)],
    "ppt-plan": [("PPT",3),("ppt",3),("大纲",2),("演示",2),("董事会",1),("幻灯",2)],
    "engineering": [("单测",3),("重复提交",3),("幂等",3),("bug",2),("报错",2),("接口",1)],
    "copy-deai": [("改口语",3),("口语点",3),("口语些",3),("口语",2),("去AI味",3),("改文案",2),("这句话",1)],
    "research-teardown": [("出处",3),("转载",2),("原始证据",3),("拆解",2),("来源",1)],
    "video-film": [("推近镜头",2),("运镜",2),("宣传片",3),("分镜",2)],
    "livestream": [("直播",3),("直播间",3)],
    "platform-ops": [("美团",2),("抖音来客",3),("团购上架",2)],
    "office-doc": [("表格",2),("文档",1),("Excel",2)],
    "brand-delivery": [("品牌",1),("云间创拓",3)],
    "short-video-marketing": [("短视频营销",3),("引流视频",2)],
    "dish-gif": [("菜品GIF",3),("动图",1)],
    "automation-team": [("自动化",2),("搭团队",2),("定时任务",2)],
    "creative-training": [("创作训练",3),("原作拆解",2)],
    "xunhuanjia": [("循环家",3),("二手",1)],
    "life-services": [("订酒店",2),("机票",2),("购物",1)],
    "store-ops-plan": [("营销方案",2),("经营方案",2),("门店活动",2)],
}
STAGE_GATES = [
    (("只看大纲","先看大纲","只要大纲"), "阶段门槛: 只交大纲，不做成品/不建站"),
    (("先给标题","先出标题","只要标题"), "阶段门槛: 先交标题，不生成图片、不发布"),
    (("别出真人","不要真人","先预演"), "阶段门槛: 只做预演，不出真人成片"),
    (("数字一个别改","数字别改","别改数字"), "保留项: 数字与事实原样，只改表达"),
    (("保留镜头","镜头不变"), "保留项: 镜头/机位锁定，只换指定对象"),
    (("不写回","不要写回"), "限制: 只核对不写回原数据"),
    (("禁止真实提交","不要真实提交","别真提交"), "限制: 只修代码与测试，不做真实提交"),
    (("不要只看转载","别只看转载"), "限制: 须追原始证据，转载只作线索"),
]
SHORT_QUESTIONS = ("星期几","几号","几点","天气怎么样")

def _cm16_rows(name):
    path = os.path.join(BASE, "cm16", name)
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]

def _overlap(query, text):
    words = [w for w in ("原片","复刻","转背","换位","双人舞","白模","预演","尾帧","拼接","闭眼","定妆","字幕","产品","玻璃","包装","标题","小红书","看板","销售额","口径","首屏","小屏","大纲","PPT","单测","重复提交","口语","数字","出处","转载","色板","水粉","推近","运镜","镜头","动作","姿势","人物","脸","服装","案例","提示","分镜","品牌","官网","门店","直播","海报","视频","图片","文案","研究","工程") if w in query]
    return sum(1 for w in words if w in text)

BANNED_TERMS = ("jev", "typesafe", "moneyprinterturbo")  # 用户已撤销，技能/市场/回退均排除，不恢复不安装

def _banned(text):
    low = str(text).lower().replace("-", "").replace("_", "").replace(" ", "")
    return any(b in low for b in BANNED_TERMS)

def _intent(query):
    q = query
    return {
        "dance": any(w in q for w in ("跳舞", "双人舞", "舞蹈", "转背", "换位")),
        "white": any(w in q for w in ("白模", "预演", "骨架")),
        "subtitle_only": "字幕" in q and any(w in q for w in ("仅", "只改", "只修", "改为", "改成")),
        "glass_product": any(w in q for w in ("玻璃瓶", "玻璃", "瓶")) and any(w in q for w in ("换产品", "只换", "包装")),
        "title_stage": "标题" in q,
        "colloquial": any(w in q for w in ("口语", "去AI味")),
        "unit_test": any(w in q for w in ("单测", "重复提交", "幂等")),
        "web": any(w in q for w in ("官网", "网页", "首屏", "小屏", "网站")),
        "palette_camera": any(w in q for w in ("色板", "推近", "运镜")),
        "tail_frame": any(w in q for w in ("尾帧", "续拍", "接戏")),
    }

def _prompt_card_excerpt(lib_row, query):
    """library V6-P- 后缀关联 codex cards.jsonl 完整正文，取与意图细节相关的句子。"""
    cid = lib_row["id"].split("V6-P-")[-1]
    path = os.path.join(os.path.dirname(BASE), "codex-workbench", "creative", "cards.jsonl")
    if not os.path.exists(path):
        return None
    card = None
    for line in open(path, encoding="utf-8"):
        if line.strip():
            c = json.loads(line)
            if c.get("id") == cid:
                card = c; break
    if not card:
        return None
    detail_words = [w for w in ("液面", "背光", "瓶肩", "瓶口", "厚底", "折射", "标签", "高光", "标题", "副标题", "白模", "预演", "字幕", "时间", "音轨", "锁定") if w in card.get("prompt", "")]
    sentences = [x.strip() for x in re.split(r"[。\n]", card.get("prompt", "")) if x.strip()]
    picked = [x for x in sentences if any(w in x for w in detail_words)][:2]
    checks = "；".join(card.get("acceptance_checks", [])[:2])
    return f"[提示卡正文] {lib_row['id']}->{cid} {card['title']} | 适用段:{'。'.join(picked)[:220]} | 验收:{checks[:140]}"

def _bigrams(text):
    t = re.sub(r"[^\u4e00-\u9fffA-Za-z0-9]", "", str(text))
    return {t[i:i+2] for i in range(len(t)-1)}

def _index_entries():
    path = os.path.join(BASE, "cm16", "index.jsonl")
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]

def _entry_body(e, query):
    """按类别读命中正文，摘取按本题词义评分的句子；保留来源与限制。"""
    ref = e.get("ref", "")
    qbg = _bigrams(query)
    def pick_sentences(text, n=2):
        sents = [x.strip() for x in re.split(r"[。\n；]", str(text)) if len(x.strip()) >= 6]
        scored = sorted(sents, key=lambda x: -len(qbg & _bigrams(x)))
        return "。".join(scored[:n])[:220]
    if ref.startswith("cards#"):
        cid = ref.split("#", 1)[1]
        path = os.path.join(os.path.dirname(BASE), "codex-workbench", "creative", "cards.jsonl")
        for line in open(path, encoding="utf-8"):
            if line.strip():
                c = json.loads(line)
                if c.get("id") == cid:
                    return f"适用段:{pick_sentences(c.get('prompt',''))} | 验收:{'；'.join(c.get('acceptance_checks',[])[:2])[:130]}"
    if ref.startswith("x#"):
        for c in _cm16_rows("x-cards.jsonl"):
            if c["id"] == e["id"]:
                return f"apply:{c['apply'][:110]} | check:{c['check'][:110]}"
    if ref.startswith("assets#"):
        note = "仅技术参考，不能替代连续动作证据" if e["title"] == "Dance_Loop" else "Mac清单，本端无文件不报可用"
        return f"mac_check:{e['output']} | {note}"
    if ref.startswith("camera#"):
        for c in _cm16_rows("camera.jsonl"):
            if c["id"] == e["id"] and c.get("samples"):
                return f"fields:{','.join(c['fields'])} | 首样点:{c['samples'][0]} | 末样点:{c['samples'][-1]}"
    if ref.startswith("atlas#"):
        return f"colors:{e['output']}"
    if ref.startswith("method#"):
        path = os.path.join(os.path.dirname(BASE), "codex-workbench", "methods", e["id"] + ".md")
        if os.path.exists(path):
            return pick_sentences(open(path, encoding="utf-8", errors="ignore").read())
    if ref.startswith("entity#"):
        return e["output"]
    if ref.startswith("record#"):
        return f"采纳字段:{e['output'][:220]}"
    return f"{e.get('terms','')[:130]}"

def cm16_search(query, main="", limit=3):
    """通用按需检索：精确名/ID优先，字段/中文词组/别名/领域/排除/阶段排序，多意图分段取项，可空。"""
    intent = _intent(query)
    entries = _index_entries()
    # 业务/阶段限定候选：跨域须明确第二意图(类别词)
    DOMAIN_CATS = {
        "store": ("方法", "技能", "能力对照", "X卡", "分工"),
        "copy": ("提示卡", "X卡", "方法", "技能"),
        "engineering": ("方法", "技能", "能力对照"),
        "research": ("方法", "技能", "X卡", "案例来源"),
        "website": ("提示卡", "X卡", "技能", "方法"),
        "ppt": ("提示卡", "技能", "方法", "X卡"),
        "poster": ("色板", "提示卡", "X卡", "服装", "案例来源"),
        "video": ("X卡", "提示卡", "运镜", "色板", "音效", "姿势", "服装", "案例来源", "分镜案例"),
    }
    def domain_key(m):
        if m.startswith("store") or m in ("platform-ops", "livestream", "xunhuanjia"):
            return "store"
        if m in ("copy-deai", "xhs-carousel", "short-video-marketing", "creative-training"):
            return "copy"
        if m in ("engineering", "automation-team"):
            return "engineering"
        if m == "research-teardown":
            return "research"
        if m in ("website-design", "brand-delivery"):
            return "website"
        if m in ("ppt-plan", "office-doc"):
            return "ppt"
        if m in ("poster-image", "product-replacement", "dish-gif"):
            return "poster"
        return "video" if m else ""
    allowed = DOMAIN_CATS.get(domain_key(main), ()) if main else ()
    CAT_WORDS = {"色板": "色板", "配色": "色板", "运镜": "运镜", "镜头": "运镜", "音效": "音效",
                 "服装": "服装", "姿势": "姿势", "案例": "案例来源", "白模": "资产", "动作": "资产", "模型": "资产"}
    STOP = {"方法", "参考", "使用", "需要", "可以", "进行", "通过", "相关", "内容", "原方法文档摘编", "仅供任务内参考"}
    segments = [x for x in re.split(r"[，、；]|再给|再|和|并", query) if len(x.strip()) >= 2] or [query]
    limit = max(limit, min(6, len(segments) + 2))
    if any(w in query for w in ("双角色", "两个人", "双人")) and "角色" in query:
        segments = segments + ["character-female 角色 点头 摇头", "character-male 角色 点头 摇头"]
        limit = max(limit, 4)
    if "白模" in query and any(w in query for w in ("舞蹈", "舞步", "跳舞", "舞")):
        segments = segments + ["Mannequin 白模 人台", "Dance_Loop 舞蹈动作载体"]
        limit = max(limit, 4)
    picked, seen, all_scored = [], set(), []
    for seg in segments:
        if seg.strip().startswith(("别", "不要", "不生成", "不发", "不改")):
            continue  # 否定段是排除项，不作检索意图
        seg_lex = re.sub(r"[0-9]+", "", seg)
        qbg = _bigrams(seg_lex)
        scored = []
        explicit_cats = {v for w, v in CAT_WORDS.items() if w in seg}
        for e in entries:
            if _banned(e["id"] + " " + e["title"]):
                continue
            if "status=rejected" in e.get("limit", "") or "status=isolated" in e.get("limit", ""):
                continue  # 拒绝版不复用，失败隔离
            if e.get("ref", "").startswith("record#") and e.get("domain") not in ("global", "anonymous", ""):
                if e["domain"] not in query:
                    continue  # 项目隔离：跨项目反馈不泄漏
            if "双层" in query and "单层" in e["terms"]:
                continue
            if "单层" in query and "双层" in e["terms"]:
                continue
            neg = re.findall(r"(?:别|不要|不含)([\u4e00-\u9fff]{2,4})", query)
            if any(n in e["terms"] or n in e["title"] for n in neg):
                continue
            if "draft" in e["id"] and "草稿" not in query:
                continue  # 金额查账不命中草稿核对
            if e["cat"] == "运镜" and not any(w in query for w in ("运镜", "机位参数", "推近", "推远", "环绕", "横移", "拉远", "镜头参数")):
                continue  # 无明确镜头意图不加运镜
            if intent["title_stage"] and "标题" not in e["title"]:
                continue  # 只要标题不走正文
            if e["cat"] == "X卡" and e.get("domain") and domain_key(e["domain"]) != domain_key(main) and not explicit_cats:
                continue
            if allowed and not (e["cat"] in allowed or e["cat"] == "实体文件" or e.get("ref", "").startswith("record#") or e["cat"].startswith("资产") and "video" == domain_key(main)
                                or e["cat"] in explicit_cats or e["cat"].startswith("资产") and "资产" in explicit_cats
                                or e.get("domain") == main):
                continue
            if intent["subtitle_only"] and "转场" in e["title"]:
                continue
            if not intent["web"] and any(w in e["title"] for w in ("网页审美", "字体灵感")):
                continue
            if intent["unit_test"] and any(w in e["title"] for w in ("三维", "代码视频")):
                continue
            score = 0
            lexical = 0
            eid = e["id"]
            if eid.isdigit():
                # 纯数字ID仅明确索要该类编号时采用，金额/日期不可匹配
                if re.search(r"(色板|编号|ID|id|号)\s*" + eid + r"(?![0-9])", seg) or re.search(eid + r"\s*(号|色板)", seg):
                    score += 100; lexical += 100
            elif re.search(r"(?<![A-Za-z0-9])" + re.escape(eid) + r"(?![A-Za-z0-9])", seg, re.I):
                score += 100; lexical += 100
            if e["title"] and len(e["title"]) >= 3 and e["title"] in seg:
                score += 80; lexical += 80
            # 字段词组：terms 中 >=2字词组出现在查询
            seen_w = set()
            for w in re.split(r"[\s/·,，、]+", e["terms"]):
                if w.isdigit():
                    continue
                if len(w) >= 2 and w in seg_lex and w not in STOP and w not in seen_w:
                    seen_w.add(w); score += 6; lexical += 6
            for w in re.split(r"[\s/·,，、]+", e["title"]):
                if w.isdigit():
                    continue
                if len(w) >= 2 and w in seg_lex and w not in STOP and w not in seen_w:
                    seen_w.add(w); score += 10; lexical += 10
            bg = min(15, 3 * len(qbg & _bigrams(e["title"] + e["terms"])))
            score += bg; lexical += bg
            cat = e["cat"]
            if cat == "实体文件":
                score += 22  # 有文件的同语义实体优先于只有目录的候选
            elif cat in ("X卡", "提示卡"):
                score += 8
            elif cat.startswith("资产") or cat in ("运镜", "色板"):
                score += 6
            elif cat.startswith("外部"):
                score -= 6
            elif cat in ("方法", "技能", "能力对照"):
                score -= 4
            if "白模" in seg and "白模" in cat:
                score += 10
            if cat in ("音效", "服装", "姿势") and cat not in seg:
                score -= 8
            if main and e.get("domain") == main:
                score += 3
            if e["cat"].split(":")[-1] in seg or e["cat"] in seg:
                score += 6
            need = 21 if cat in ("技能", "分工", "能力对照") or cat.startswith("外部") else (3 if cat in ("X卡", "提示卡") and (domain_key(e.get("domain","")) == domain_key(main) or intent["title_stage"]) else 6)
            if lexical >= need and score >= 9:  # 类别加权不能代替有效命中
                scored.append((-score, e["id"], e))
        all_scored += scored
        for _, _, e in sorted(scored, key=lambda x:(x[0],x[1]))[:1]:
            key = e["cat"] + "#" + e["id"]
            if key not in seen and len(picked) < limit:
                # 同类只取最相关一项，避免凑数（多意图时不同段可取不同类）
                if any(p["cat"] == e["cat"] for p in picked) and e["cat"] not in ("实体文件",) and not e["cat"].startswith("资产"):
                    continue
                seen.add(key); picked.append(e)
    for neg, _, e in sorted(all_scored, key=lambda x:(x[0],x[1])):
        if -neg < 18:
            continue
        if len(picked) >= limit:
            break
        if any(p["id"] == e["id"] for p in picked):
            continue  # 按实体关联去重：同编号只留实体文件
        key = e["cat"] + "#" + e["id"]
        if key in seen or (any(p["cat"] == e["cat"] for p in picked) and e["cat"] not in ("实体文件",) and not e["cat"].startswith("资产")):
            continue
        seen.add(key); picked.append(e)
    return picked[:limit]

def cm16_resources(main, query):
    out = []
    picked = cm16_search(query, main, limit=3)
    for e in picked:
        out.append(f"[{e['cat']}] {e['id']} {e['title'][:50]} | 来源:{e['source']} | 限制:{e['limit']} | {_entry_body(e, query)}")
    # 执行保障补查：只命中目录但实体文件存在时，核 assets.json 并打开文件验摘要，显式标补查
    ea = os.path.join(BASE, "cm16", "entity-assets", "assets.json")
    if os.path.exists(ea):
        import hashlib as _h
        entities = {a["id"]: a for a in json.loads(open(ea, encoding="utf-8").read())}
        picked_ids = {e["id"] for e in picked if e["cat"] == "实体文件"}
        for e in picked:
            if e["cat"] != "实体文件" and e["id"] in entities and e["id"] not in picked_ids:
                a = entities[e["id"]]
                fp = os.path.join(BASE, "cm16", "entity-assets", a["file"])
                if os.path.exists(fp):
                    sha = _h.sha256(open(fp, "rb").read()).hexdigest()
                    out.append(f"[补查实体] {a['id']} {a['name']} | path=cm16/entity-assets/{a['file']} sha256={sha[:16]} meshes={a['meshes']} skins={a['skins']} clips={len(a['clips'])} | 补查命中，非直接命中，未用户验收")
                    picked_ids.add(e["id"])
    return out

def deliverable_route(q):
    """交付物+限制评分选主链；返回 (main, aux, rule) 或 None。"""
    scores = {}
    for cid, signals in DELIVERABLE_SIGNALS.items():
        sc = sum(w for kw, w in signals if kw in q)
        if sc:
            scores[cid] = sc
    if not scores:
        return None
    # 限制修正：大纲阶段压过建站；标题阶段压过生成；看板对不上压过普通问数
    if "大纲" in q and ("PPT" in q or "ppt" in q or "演示" in q):
        scores["ppt-plan"] = scores.get("ppt-plan",0) + 4
        scores.pop("website-design", None)
    if "小红书" in q and "标题" in q:
        scores["xhs-carousel"] = scores.get("xhs-carousel",0) + 3
    if "看板" in q and "对不上" in q:
        scores["store-dashboard"] = scores.get("store-dashboard",0) + 3
    ranked = sorted(scores, key=lambda cid: (-scores[cid], cid))
    main = ranked[0]
    aux = [c for c in ranked[1:] if scores[c] >= 2][:2]
    return main, aux, f"交付物与限制优先评分 {scores}，主链取最高分，不只靠最长触发词"


def route(query):
    """读真实链/团定义做唯一主链裁决。普通任务无特殊规则时按触发词具体度选主链。"""
    with open(os.path.join(BASE, "chains", "chains.jsonl"), encoding="utf-8") as f:
        chains = [json.loads(line) for line in f if line.strip()]
    with open(os.path.join(BASE, "teams", "teams.json"), encoding="utf-8") as f:
        teams = json.load(f)
    by_id = {c["id"]: c for c in chains}
    matched = {}
    for c in chains:
        hits = [t for t in c.get("triggers", []) if t in query]
        if hits:
            matched[c["id"]] = hits
    q = query.replace(" ", "")
    main = aux = excluded = None
    rule = ""
    methods = []
    if "只改字幕" in q or ("字幕" in q and any(k in q for k in ("只修", "修第", "改第", "只改", "仅将", "仅把", "改为", "改成", "换成"))):
        main, aux, rule = "footage-edit", [], "只改字幕优先后期，跳过生成"
        excluded = [cid for cid in matched if cid != main]
    elif any(k in q for k in ("交换站位", "遮挡后", "核对衣服和脸", "分别核对")):
        main, aux, rule = "media-replica", ["ai-short-drama"], "人物遮挡/交换站位走复刻加角色连续性,分别核衣服与脸"
        excluded = [cid for cid in matched if cid != main and cid not in aux]
    elif any(k in q for k in ("整盘揭贴", "贴纸一样揭", "像贴纸", "前盘别动", "前盘静止", "后面那一盘")):
        main, aux, rule = "product-replacement", [], "整盘贴纸揭起走产品保真:前盘静止,后盘菜与原盘沿整体揭起不重绘,不是揭透明膜"
        excluded = [cid for cid in matched if cid != main]
    elif "缺舞蹈案例" in q or "缺案例" in q:
        main, aux, rule = "media-replica", [], "缺案例只按主题索引，不批量加载"
        methods.append(METHOD_INDEX["muse-cases"])
        excluded = [cid for cid in matched if cid != main]
    elif any(k in q for k in ("Blender导演台", "白模预演", "三维体块预演", "动作数据导入", "motion-v1", "逐帧动作核对")):
        main, rule = "cine-motion-preview", "明确动作预演走Blender导演台适配器，定妆动作分验，不调用生成额度"
        aux = ["ai-short-drama"] if any(k in q for k in ("指定真人", "真人", "双人", "两位", "角色", "定妆")) else []
        excluded = [cid for cid in matched if cid != main and cid not in aux]
    elif ("原片" in q and any(k in q for k in ("跳舞","跳一遍","转背","换位","背对","舞蹈"))) or "照着原片跳一遍" in q or ("media-replica" in matched and any(k in q for k in ("两人", "双人", "背身", "导演稿"))) or (("复刻" in q or "指定真人" in q) and any(k in q for k in ("双人舞", "舞蹈", "视频", "原片", "原舞", "舞者", "两人", "背身", "导演稿"))):
        main, rule = "media-replica", "复刻/指定真人优先复刻链加角色链，跳过普通生成"
        aux = ["ai-short-drama"] if any(k in q for k in ("指定真人", "真人", "双人", "两位", "两人", "角色", "脸")) else []
        excluded = [cid for cid in matched if cid != main and cid not in aux]
        if "video-film" not in excluded and "video-film" in matched:
            excluded.append("video-film")
    elif any(k in q for k in ("品牌动态网页", "品牌网页", "品牌") ) and any(k in q for k in ("网页", "动态", "网站", "官网")):
        main, aux, rule = "website-design", ["brand-delivery"], "品牌网页动效走设计建站团"
        methods.append(METHOD_INDEX["brand-web-motion"])
        excluded = [cid for cid in matched if cid != main and cid not in aux]
    elif any(k in q for k in ("光学海报", "品牌海报")):
        main, aux, rule = "poster-image", [], "品牌海报光学法走图片视觉团"
        methods.append(METHOD_INDEX["optical-poster"])
        excluded = [cid for cid in matched if cid != main]
    elif len(q) <= 12 and any(k in q for k in SHORT_QUESTIONS):
        print(f"查询: {query}")
        print("唯一主链: 无（短问直答，不查整库）")
        return 0
    elif deliverable_route(q):
        main, aux, rule = deliverable_route(q)
        excluded = [cid for cid in matched if cid != main and cid not in aux]
    elif matched:
        # 普通任务保持原样：触发词最长（最具体）者为主链，其余命中为辅链
        ranked = sorted(matched, key=lambda cid: (-max(len(t) for t in matched[cid]), cid))
        main, aux, rule = ranked[0], ranked[1:], "普通任务按触发词具体度选主链"
        excluded = []
        if "微表情" in q and any(k in q for k in ("角色图", "指定真人")) and "ai-short-drama" not in aux:
            aux.append("ai-short-drama")
    print(f"查询: {query}")
    print("命中链: " + ("; ".join(f"{cid}({','.join(h)})" for cid, h in matched.items()) or "无"))
    if not main:
        resource_intent = any(w in q for w in ("套餐", "实体", "素材", "都要", "现成")) and not any(w in q for w in ("视频", "短片", "生成", "出片"))
        print("唯一主链: " + ("素材检索（资源意图，不走视频生成）" if resource_intent else "无（未裁决，普通任务保持原样，走原目录检索）"))
        for r in cm16_resources("", query):
            if resource_intent and "[提示卡]" in r:
                continue
            print("CM16资源: " + r)
        for prop in ("柜台", "桌子", "热狗", "椅子"):
            if prop in q:
                print(f"缺道具: {prop}（库内无实体文件）")
        return 0
    c = by_id[main]
    print(f"唯一主链: {main}（{c.get('name','')}）")
    print("辅链: " + (", ".join(aux) or "无"))
    print("排除: " + (", ".join(excluded) or "无"))
    print(f"裁决依据: {rule}")
    print("停点/门槛: " + "；".join(c.get("gates", [])))
    print("专家团: " + (", ".join(t["id"] for t in teams if main in t.get("chains", [])) or "无"))
    print("分工: 选型=主链裁决 | 执行=选中资源正文 | 复核=验收/反例核对（分开取用）")
    for m in methods:
        print("方法索引: " + m)
    for r in selected_resources(main, query):
        print("选中资源: " + r)
    for keys, gate in STAGE_GATES:
        if any(k in q for k in keys):
            print(gate)
    for r in cm16_resources(main, query):
        print("CM16资源: " + r)
    print("状态区分: 已登记=目录有条目; 可读=入口文件实读; 仅查阅=读了未执行; 实际执行=本命令/工具真跑; 未命中=触发词与规则均无; 缺资源=条目在但入口文件缺失")
    if main == "cine-motion-preview":
        print("模型文本: 本链只做动作预演，不进生成框、不调用视频生成额度；定妆与成片另行验收")
    if main in ("video-film", "media-replica", "ai-short-drama"):
        print("模型文本: 只送中文导演描述进生成框；任务号/额度/审核/工具/回执等技术与调度内容与模型文本完全分离，不送生成框；FACS仅后台转成可见变化")
    if main == "footage-edit":
        print("模型文本: 只改字幕不进导演描述流程，不进生成框")
    return 0


def main():
    ap = argparse.ArgumentParser(description="只读检索技能目录")
    ap.add_argument("terms", nargs="+", help="关键词，全部命中才返回")
    ap.add_argument("--all", action="store_true", help="查全量 8,960 条登记（默认只查已安装）")
    ap.add_argument("--routing", action="store_true", help="查逐条分团表 routing-catalog.tsv（含团/链/启用层级）")
    ap.add_argument("--team", default="", help="按团过滤，如 ai-film/ops-marketing（配合 --routing）")
    ap.add_argument("--activation", default="", help="按启用层级过滤，如 A-直接启用/D-候选线索（配合 --routing）")
    ap.add_argument("--status", default="", help="按状态过滤，如 实际跑通/已安装/已读/仅检索")
    ap.add_argument("--limit", type=int, default=10)
    ap.add_argument("--route", action="store_true", help="按需路由裁决：读 chains/chains.jsonl 与 teams/teams.json，输出唯一主链/辅链/排除/停点")
    args = ap.parse_args()
    if args.route:
        return route(" ".join(args.terms))

    fname = "routing-catalog.tsv" if args.routing else "all-catalog.tsv" if args.all else "installed.tsv"
    path = os.path.join(BASE, "catalog", fname)
    rows = load(path)
    # 口语词到目录用词的同义扩展（组内任一命中即可）
    aliases = {
        "酥皮": ["酥皮", "拿破仑", "甜品", "微距", "菜品"],
        "端盘": ["端盘", "端持", "餐盘", "上菜", "动作"],
        "缺数": ["缺数", "缺失", "空值", "数据质量"],
        "海报": ["海报", "poster"],
        "门店": ["门店", "五家店", "五店", "经营"],
    }
    groups = [aliases.get(t, [t]) for t in args.terms]
    groups = [[t.lower() for t in g] for g in groups]
    hits = []
    for r in rows:
        if args.status and r.get("status") != args.status:
            continue
        if args.team and r.get("team") != args.team:
            continue
        if args.activation and r.get("activation") != args.activation:
            continue
        fields = {
            "name": (r.get("dir", "") + " " + r.get("name", "")).lower(),
            "intents": (r.get("intents") or "").lower(),
            "purpose": (r.get("purpose") or r.get("description") or "").lower(),
            "domain": (r.get("domain") or "").lower(),
            "rest": " ".join(str(v) for v in r.values()).lower(),
        }
        score = 0
        ok = True
        for group in groups:
            best = 0
            for t in group:
                if t in fields["name"]:
                    best = max(best, 5)
                elif t in fields["intents"]:
                    best = max(best, 3)
                elif t in fields["purpose"]:
                    best = max(best, 2)
                elif t in fields["domain"]:
                    best = max(best, 1)
                elif t in fields["rest"]:
                    best = max(best, 1)
            if best == 0:
                ok = False
                break
            score += best
        if ok:
            hits.append((score, r))
    # 相关度优先，同分实际跑通优先
    rank = {"实际跑通": 0, "已安装": 1, "已保存": 2, "已读": 3, "依赖外部服务": 4, "仅检索": 5}
    hits.sort(key=lambda x: (-x[0], rank.get(x[1].get("status", ""), 9), x[1].get("name", "")))
    hits = [r for _, r in hits]
    scope = "逐条分团表" if args.routing else "全量登记" if args.all else "已安装索引"
    print(f"命中 {len(hits)} 条（{scope}），显示前 {min(args.limit, len(hits))} 条")
    for r in hits[: args.limit]:
        loc = r.get("relative_path") or r.get("source") or "地址未登记"
        extra = f" | {r.get('team_name','')}/{r.get('chain','')} | {r.get('activation','')}" if r.get("team") else ""
        print(f"- [{r.get('status','')}] {r.get('name','')} | {r.get('kind','')} | {loc}{extra}")
        purpose = (r.get("purpose") or r.get("description") or "").strip()
        if purpose:
            print(f"  {purpose[:160]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
