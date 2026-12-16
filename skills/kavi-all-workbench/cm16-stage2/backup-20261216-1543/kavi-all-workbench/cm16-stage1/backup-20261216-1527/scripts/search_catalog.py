#!/usr/bin/env python3
"""只读检索 Kavi 全技能目录。默认只查已安装索引；--all 查 8,942 条全量登记。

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
    "website-design": [("导演", "director-3d-for-agent", "空间机位预演(已装未跑通)")],
}

def selected_resources(main, query=""):
    # MU1216C: 从技能正文(非description)提取与当前镜头相关的一条具体方法,标行号;无相关行报缺
    status = {}
    inst = os.path.join(BASE, "catalog", "installed.tsv")
    if os.path.exists(inst):
        for r in load(inst):
            status[r.get("dir") or r.get("name")] = r.get("status", "")
    terms = [t for t in ("背身","背对","朝镜头","转正","回正","转背","相向","导演稿","双人","舞","揭","贴纸","前盘","后盘","原盘","原菜","菜品","盘子","字幕","复刻","原片","动作","重心","脚步","身份","服装","衣服","脸","遮挡","交换","站位","骨架","白模","预演","漂移","接缝","尾帧","规格","锁定","不变","校验","检查","核对") if t in query]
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
        "剪辑": ["subtitle","cue","timing","check","字幕","校验","时间"],
        "导演": ["prompt","shot","camera","reference","镜头","参考","分镜"],
        "提示词": ["prompt","shot","frame","镜头","分段","抽帧"],
    }
    out = []
    for cat, name, use in RESOURCE_MAP.get(main, []):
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
            if score >= 4 and (best is None or score > best[0]):
                best = (score, i, s)
        if best is None:
            out.append(f"[{cat}] {name} | 状态:{status.get(name,'未登记')} | 出处:custom-skills/{name}/SKILL.md | 用于:{use} | 缺:正文未读到与当前镜头相关的方法")
        else:
            out.append(f"[{cat}] {name} | 状态:{status.get(name,'未登记')} | 出处:custom-skills/{name}/SKILL.md:L{best[1]} | 用于:{use} | 采用动作:{best[2][:170]}")
    return out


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
    if "只改字幕" in q or ("字幕" in q and any(k in q for k in ("只修", "修第", "改第", "只改"))):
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
    elif "照着原片跳一遍" in q or ("media-replica" in matched and any(k in q for k in ("两人", "双人", "背身", "导演稿"))) or (("复刻" in q or "指定真人" in q) and any(k in q for k in ("双人舞", "舞蹈", "视频", "原片", "原舞", "舞者", "两人", "背身", "导演稿"))):
        main, rule = "media-replica", "复刻/指定真人优先复刻链加角色链，跳过普通生成"
        aux = ["ai-short-drama"] if any(k in q for k in ("指定真人", "真人", "双人", "两位", "两人", "角色")) else []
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
        print("唯一主链: 无（未裁决，普通任务保持原样，走原目录检索）")
        return 0
    c = by_id[main]
    print(f"唯一主链: {main}（{c.get('name','')}）")
    print("辅链: " + (", ".join(aux) or "无"))
    print("排除: " + (", ".join(excluded) or "无"))
    print(f"裁决依据: {rule}")
    print("停点/门槛: " + "；".join(c.get("gates", [])))
    print("专家团: " + (", ".join(t["id"] for t in teams if main in t.get("chains", [])) or "无"))
    for m in methods:
        print("方法索引: " + m)
    for r in selected_resources(main, query):
        print("选中资源: " + r)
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
    ap.add_argument("--all", action="store_true", help="查全量 8,942 条登记（默认只查已安装）")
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
