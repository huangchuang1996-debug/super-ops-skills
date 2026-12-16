"""Select local Xiaohongshu skills for an interpreted request."""

EVIDENCE = ("collect-evidence", "media-intelligence")
SCREEN = ("screen-comparable-notes", "wb-xhs-low-follower-pattern")
FIT = ("check-audience-and-click-reason", "xiaohongshu-content")
TOPICS = ("choose-topics", "native-writing")
BODY = ("write-body", "native-writing")
TITLE = ("write-title", "xiaohongshu-title")

SINGLE_OR_FIXED = {
    "titles": (TITLE,),
    "body": (BODY,),
    "rewrite": (("revise-draft", "native-writing"),),
    "humanize": (("revise-voice", "humanizer-zh"),),
    "complete-draft": (BODY, TITLE),
    "customer-body": (("write-customer-perspective", "customer-seeding-copy"),),
    "customer-note": (("write-customer-perspective", "customer-seeding-copy"), TITLE),
    "cover": (("make-cover", "imagegen"),),
    "cards": (("make-card-set", "baoyu-xhs-images"),),
    "review": (("review-copy", "yuwen-publish-precheck"),),
    "comment-draft": (("draft-comments", "native-writing"),),
    "conversion": (("plan-conversion", "xiaohongshu-conversion-path"),),
    "diagnose": (("diagnose-note", "xiaohongshu-content"),),
    "metrics": (("analyze-metrics", "media-analytics"),),
    "publish-pack": (("package-copy", "self-media-platform-copywriting"),),
    "publish": (("publish-to-platform", "media-platform-ops"),),
    "interact": (("send-platform-interaction", "media-platform-ops"),),
    "readback": (("verify-platform-object", "media-platform-ops"),),
}
INTENTS = ("research", "compare", "topics", "note", *SINGLE_OR_FIXED)
MATERIALS = ("topic", "samples", "materials", "draft")
PLATFORM_INTENTS = {"publish", "interact", "readback"}


def sequence(intent, have, refresh=False, local_only=False):
    if local_only and intent in PLATFORM_INTENTS:
        raise ValueError("指定的阶段需要访问平台，不能与 --local-only 同用。")
    if intent == "complete-draft" and "draft" not in have:
        raise ValueError("沿用原稿补写需要 --have draft。")
    if intent in SINGLE_OR_FIXED:
        if refresh:
            raise ValueError("该意图只处理指定阶段。补站内数据请用 research、compare、topics 或 note。")
        return SINGLE_OR_FIXED[intent]

    needs_topic = intent == "topics" or (intent == "note" and (refresh or "topic" not in have))
    needs_screening = intent in ("research", "compare") or needs_topic
    collect = needs_screening and not local_only and (refresh or intent == "research" or "samples" not in have)
    steps = [EVIDENCE] if collect else []
    if needs_screening:
        steps.append(SCREEN)
    if intent == "compare":
        steps.append(("verify-cross-note-patterns", "native-writing"))
    if intent == "note" and not needs_topic:
        steps.append(FIT)
    if needs_topic:
        steps.extend((FIT, TOPICS))
    if intent == "note":
        steps.extend((BODY, TITLE))
    return steps


def plan(intent, have, refresh, local_only, resolve):
    steps = []
    for role, name in sequence(intent, set(have), refresh, local_only):
        step = resolve(name, role)
        step["effect"] = (
            "external-platform-action" if role in {"publish-to-platform", "send-platform-interaction"}
            else "platform-read" if role in {"collect-evidence", "verify-platform-object"}
            else "local-or-native-work"
        )
        steps.append(step)
    return {
        "schema_version": "1.0",
        "mode": "plan-only-no-execution",
        "platform": "xiaohongshu",
        "intent": intent,
        "existing_inputs": list(dict.fromkeys(have)),
        "local_only": local_only,
        "steps": steps,
        "instructions": "原生步骤直接完成，其余按实际路径读取，重复入口只读一次。站内取证使用用户指定的 Codex 原生入口；对外动作依据本轮授权。",
    }


def add_parser(commands):
    parser = commands.add_parser("xhs-plan", help="为小红书笔记按阶段解析本机技能")
    parser.add_argument("--intent", choices=INTENTS, required=True)
    parser.add_argument("--have", choices=MATERIALS, action="append", default=[])
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument("--refresh", action="store_true", help="按当前任务刷新站内样本")
    scope.add_argument("--local-only", action="store_true", help="使用已提供或本地证据，不进行平台访问")
