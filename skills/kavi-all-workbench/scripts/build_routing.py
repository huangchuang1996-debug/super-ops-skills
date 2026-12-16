#!/usr/bin/env python3
"""把 catalog/all-catalog.tsv 逐条分团、分链、定理解层级与启用门槛。

输出 catalog/routing-catalog.tsv 与 catalog/team-dossiers.md。
这是登记级理解：依据名称、用途、focus_area、domain、状态、许可与依赖字段分类，
不等于亲读全部原文。仅检索条目仍是线索，启用前必须亲读原文并核门槛。
"""
import collections
import csv
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TEAMS = {
    "ops-marketing": "运营营销专家团",
    "store-data": "门店数据与飞书专家团",
    "image-visual": "图片与视觉设计专家团",
    "ai-film": "AI影片与短视频专家团",
    "footage-post": "实拍剪辑与后期专家团",
    "copy-social": "文案与社媒专家团",
    "design-web": "设计与建站专家团",
    "office-docs": "办公文档专家团",
    "research-persona": "调研与人格学科专家团",
    "engineering-automation": "工程与自动化专家团",
    "life-services": "生活服务专家团",
    "general-knowledge": "通用知识与学科团",
}

# (team, chain, keywords) 顺序即优先级，命中分高者胜
RULES = [
    ("store-data", "store-data-qa", ["门店数据", "五店", "飞书多维", "bitable", "核销", "经营指标", "周报", "对账", "reconciliation", "数据质量"]),
    ("ops-marketing", "store-ops-plan", ["营销", "marketing", "广告", "投流", "投放", "团购", "达人", "私域", "直播", "电商", "ecommerce", "seo", "增长", "growth", "品牌", "brand", "本地生活", "门店经营", "客户", "crm", "销售", "sales"]),
    ("ai-film", "video-film", ["视频", "video", "短剧", "分镜", "storyboard", "镜头", "运镜", "动作迁移", "舞蹈", "dance", "动画", "animation", "gif", "影片", "film", "seedance", "remotion", "白模", "previz", "角色一致"]),
    ("footage-post", "footage-edit", ["剪辑", "后期", "字幕", "subtitle", "审片", "音画", "配音", "音频", "audio", "播客", "podcast", "转写", "transcript", "混音"]),
    ("image-visual", "poster-image", ["图片", "海报", "poster", "作图", "图像", "image", "摄影", "photo", "插画", "illustration", "产品图", "修图", "视觉", "visual", "字体", "typography", "配色", "color"]),
    ("copy-social", "xhs-carousel", ["小红书", "xiaohongshu", "xhs", "文案", "copy", "写作", "writing", "去ai味", "humanizer", "标题", "社媒", "social media", "公众号", "笔记", "种草", "口播", "脚本", "script"]),
    ("design-web", "website-design", ["ui", "ux", "网页", "website", "前端", "frontend", "建站", "落地页", "landing", "设计系统", "design system", "界面", "dashboard", "看板"]),
    ("office-docs", "office-doc", ["文档", "document", "ppt", "幻灯", "表格", "excel", "spreadsheet", "合同", "pdf", "word", "办公", "productivity", "会议", "meeting", "日历", "calendar", "邮件", "email"]),
    ("engineering-automation", "engineering", ["代码", "code", "开发", "developer", "编程", "api", "mcp", "agent", "智能体", "自动化", "automation", "测试", "testing", "devops", "安全", "security", "数据库", "database", "git", "路由", "router", "技能", "skill"]),
    ("research-persona", "research-teardown", ["调研", "research", "竞品", "人格", "persona", "心理", "psychology", "社会", "传播", "学科", "哲学", "历史", "文学", "创作训练", "拆解", "teardown"]),
    ("life-services", "life-services", ["购物", "shopping", "旅行", "travel", "机票", "酒店", "餐厅", "健身", "fitness", "健康", "health", "财务", "finance", "理财", "生活"]),
]

FOCUS_TEAM = {
    "设计": ("image-visual", "poster-image"),
    "营销": ("ops-marketing", "store-ops-plan"),
    "AI视频": ("ai-film", "video-film"),
    "动作迁移与角色一致性": ("ai-film", "media-replica"),
    "审片": ("footage-post", "footage-edit"),
    "音画": ("footage-post", "footage-edit"),
    "后期": ("footage-post", "footage-edit"),
    "提示词库": ("copy-social", "copy-deai"),
    "镜头复刻": ("ai-film", "media-replica"),
    "分镜白模与三维": ("ai-film", "video-film"),
    "能力路由": ("engineering-automation", "automation-team"),
}

FEISHU_OK = ("feishu", "lark", "飞书")


OVERRIDES = {
    "agent-reach": ("research-persona", "research-teardown"),
    "Agent Reach 1.6.1": ("research-persona", "research-teardown"),
    "apple-hig-review": ("design-web", "website-design"),
    "awesome-muse-skills": ("engineering-automation", "automation-team"),
    "custom.x_thread": ("research-persona", "research-teardown"),
    "x-post-reader": ("research-persona", "research-teardown"),
    "layman-prompt-library": ("image-visual", "poster-image"),
    "lieflat-less-ai-tone": ("copy-social", "copy-deai"),
    "muse-video-prompt-skill": ("ai-film", "video-film"),
    "skill-router": ("engineering-automation", "automation-team"),
    "reference_faithful_still_image": ("image-visual", "product-replacement"),
    "original_first_creative_training": ("research-persona", "creative-training"),
}


def classify(r):
    if r.get("name") in OVERRIDES:
        team, chain = OVERRIDES[r["name"]]
        return team, chain, "人工校正"
    focus = (r.get("focus_area") or "").split(";")[0].strip()
    if focus in FOCUS_TEAM:
        team, chain = FOCUS_TEAM[focus]
        return team, chain, "focus_area"
    hay = " ".join(
        [r.get("name", ""), r.get("purpose", ""), r.get("domain", ""), r.get("kind", "")]
    ).lower()
    best, best_score = None, 0
    for team, chain, kws in RULES:
        score = sum(2 if kw in (r.get("name", "").lower()) else 1 for kw in kws if kw in hay)
        if score > best_score:
            best, best_score = (team, chain), score
    if best and best_score >= 1:
        return best[0], best[1], f"关键词x{best_score}"
    return "general-knowledge", "research-teardown", "兜底通用"


def tier(r):
    status, kind = r.get("status", ""), r.get("kind", "")
    name = (r.get("name", "") + r.get("purpose", "")).lower()
    if "隔离" in kind:
        return "E-隔离待定夺", "L2-已保存登记", "未经用户处理决定不安装不运行"
    if status == "实际跑通":
        return "A-直接启用", "L4-实测验证", "按本次任务回读验收"
    if status == "已安装":
        return "B-读后启用", "L3-已装登记", "启用前读SKILL.md，标未验证，含脚本先审"
    if status in ("已保存", "已读"):
        return "C-核后启用", "L2-已读/已保存登记", "读原文核许可、no-API、依赖与重复后逐个启用"
    if status == "依赖外部服务":
        if any(k in name for k in FEISHU_OK):
            return "E-授权门槛", "L2-已登记", "飞书已批准例外，仍须当次授权与最小范围"
        return "E-外部依赖", "L1-仅登记", "默认不启用，须用户确认账号费用与风险"
    return "D-候选线索", "L1-仅检索索引", "亲读原文、去重、核许可与依赖后才可评估启用"


def flags(r):
    out = []
    if r.get("license") in ("未知", "", None):
        out.append("许可未知")
    dep = (r.get("dependency_cost") or "") + (r.get("purpose") or "")
    if any(k in dep for k in ["API", "付费", "登录", "账号", "OAuth"]):
        out.append("可能需API/付费/登录")
    if not r.get("source", "").startswith("http") and not r.get("relative_path"):
        out.append("地址未登记")
    if len(r.get("purpose") or "") < 10:
        out.append("用途登记过短")
    return "；".join(out)


def main():
    src = os.path.join(BASE, "catalog", "all-catalog.tsv")
    rows = list(csv.DictReader(open(src, encoding="utf-8"), delimiter="\t"))
    out_rows = []
    for r in rows:
        team, chain, basis = classify(r)
        act, level, nxt = tier(r)
        out_rows.append(
            {
                "id": r["id"],
                "name": r["name"],
                "kind": r["kind"],
                "status": r["status"],
                "team": team,
                "team_name": TEAMS[team],
                "chain": chain,
                "classify_basis": basis,
                "understanding_level": level,
                "activation": act,
                "next_step": nxt,
                "risk_flags": flags(r),
                "source": r.get("source", ""),
                "relative_path": r.get("relative_path", ""),
                "focus_area": r.get("focus_area", ""),
                "domain": r.get("domain", ""),
                "purpose": r.get("purpose", ""),
            }
        )
    fields = list(out_rows[0].keys())
    out = os.path.join(BASE, "catalog", "routing-catalog.tsv")
    with open(out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter="\t")
        w.writeheader()
        for r in out_rows:
            w.writerow({k: str(v).replace("\t", " ").replace("\n", " ") for k, v in r.items()})

    # 各团档案
    lines = [
        "# 各团登记档案（8,942 条逐条分团）",
        "",
        "登记级理解：按名称、用途、focus_area、domain、状态、许可与依赖分类；不等于亲读全部原文。",
        "启用层级：A 直接启用（实际跑通）/ B 读后启用（已安装）/ C 核后启用（已保存已读）/ D 候选线索（仅检索）/ E 隔离或外部依赖。",
        "",
    ]
    for team, tname in TEAMS.items():
        sub = [r for r in out_rows if r["team"] == team]
        if not sub:
            continue
        by_status = collections.Counter(r["status"] for r in sub)
        by_act = collections.Counter(r["activation"] for r in sub)
        verified = [r["name"] for r in sub if r["status"] == "实际跑通"]
        lines += [
            f"## {tname}（{team}）· {len(sub)} 条",
            f"- 状态：{'、'.join(f'{k} {v}' for k, v in by_status.most_common())}",
            f"- 启用：{'、'.join(f'{k} {v}' for k, v in by_act.most_common())}",
            f"- 实际跑通：{'、'.join(verified) if verified else '无'}",
            "",
        ]
    total_act = collections.Counter(r["activation"] for r in out_rows)
    lines += ["## 全量启用层级", "、".join(f"{k} {v}" for k, v in total_act.most_common()), ""]
    open(os.path.join(BASE, "catalog", "team-dossiers.md"), "w", encoding="utf-8").write(
        "\n".join(lines)
    )
    print("rows", len(out_rows))
    print("teams", collections.Counter(r["team"] for r in out_rows).most_common())
    print("activation", total_act.most_common())
    print("levels", collections.Counter(r["understanding_level"] for r in out_rows).most_common())


if __name__ == "__main__":
    main()
