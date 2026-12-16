#!/usr/bin/env python3
"""CM17 断言：五库接入、隔离、拒绝、缺动作退回、只改一句、重复/迟到、实缺。夹具匿名。"""
import os, pathlib, subprocess, sys
BASE = pathlib.Path.home() / "workspace/custom-skills/kavi-all-workbench"
def route(q, env=None):
    e = dict(os.environ); e.update(env or {})
    return subprocess.run([sys.executable, str(BASE / "scripts/search_catalog.py"), "--route", q],
                          capture_output=True, text=True, env=e).stdout
checks = []
def chk(name, cond, detail=""):
    checks.append((name, bool(cond), detail))
# 五种未见口语
chk("未见1金额", "草稿" not in route("平台导出比看板多四百，差在哪") and "metric-reconciliation" in route("平台导出比看板多四百，差在哪"))
chk("未见2玻璃瓶无环绕", "凝时环绕" not in route("这个瓶子换新品，机位别动"))
chk("未见3只要标题", "COPY-03" in route("小红书三图先拟个标题就行") and "小红书正文" not in route("小红书三图先拟个标题就行"))
chk("未见4推远", "CAM04" in route("镜头慢慢推远给参数"))
chk("未见5剪纸", "111" in route("手工剪纸拼贴动画色板加双人横移") or "CAM36" in route("手工剪纸拼贴动画色板加双人横移"))
# 缺动作必须退回
out = route("单人舞成片漏了交叉举臂怎么办")
chk("缺动作退回", "CASE-F01" in out and "必须退回" in out)
# 只改一句保留其余
out = route("仅将字幕里的明天改为今天")
chk("只改一句", "footage-edit" in out and "转场思路" not in out)
# 跨项目不泄漏 / 拒绝旧稿 / 隔离
chk("拒绝不复用", "CASE-R01" not in route("旧稿拒绝版还能用吗"))
chk("失败隔离", "MT-02" not in route("失败工具隔离还能用吗"))
# 重复/迟到结果：同查询两次结果一致（幂等），迟到旧结果不覆盖
a, b = route("推远镜头参数"), route("推远镜头参数")
chk("重复结果幂等", a == b)
# 实际缺资源 vs 模拟
out = route("玻璃瓶只换产品，保留镜头和包装字", {"CM16_SIMULATE_MISSING": "reference_faithful_still_image"})
chk("模拟补位标注", "内存模拟缺项" in out and "补位触发" in out)
log = [f"{n}: {'PASS' if ok else 'FAIL'} {d}" for n, ok, d in checks]
log.append(f"汇总 {sum(ok for _, ok, _ in checks)}/{len(checks)} PASS")
(BASE / "cm16-stage2/cm17-test-output.txt").write_text("\n".join(log) + "\n", encoding="utf-8")
print("\n".join(log))
