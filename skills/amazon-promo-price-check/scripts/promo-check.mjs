#!/usr/bin/env node
// 用法：node promo-check.mjs <input.json> [--json]
// 输入是你自己从卖家后台抄下来的价格和评分（不需要、也不接受任何账号凭证）。
import { readFileSync } from 'node:fs';
import { computePromoCheck, verdictText, PROMO_SOURCES, STATUS_LABEL, PROMO_TYPE_LABEL } from './promo-rules.mjs';

const args = process.argv.slice(2);
const file = args.find((a) => !a.startsWith('--'));
if (!file) {
    console.error('用法：node promo-check.mjs <input.json> [--json]\n示例：node promo-check.mjs ../examples/ped-15pct-rejected.json');
    process.exit(2);
}
const input = JSON.parse(readFileSync(file, 'utf8'));
const outcome = computePromoCheck(input);
if (!outcome.ok) {
    console.error(`输入有误，请检查这些字段：${outcome.error.fields.join(', ')}`);
    process.exit(2);
}
const r = outcome.result;
if (args.includes('--json')) {
    console.log(JSON.stringify(r, null, 2));
    process.exit(r.summary.verdict === 'blocked' ? 1 : 0);
}
const money = (n) => (n === null ? '—' : n.toFixed(2));
console.log(`# ${PROMO_TYPE_LABEL[r.promoType]} · ${r.marketplace}${input.peakEvent ? ' · 大促口径' : ''}`);
console.log(verdictText(r));
if (r.promoType === 'coupon') {
    console.log(`券后净价：${money(r.effectivePromoPrice)}；至少要给的折扣金额：${money(r.minCouponDiscount)}`);
} else {
    console.log(`计划促销价：${money(r.effectivePromoPrice)}；按已填数据最高可报：${money(r.maxAllowedPrice)}${r.bindingCeiling ? `（卡在：${r.bindingCeiling}）` : ''}`);
}
console.log('');
for (const c of r.checks) {
    console.log(`- [${STATUS_LABEL[c.status]}] ${c.title}：${c.detail}`);
    if (c.fix) console.log(`  改法：${c.fix}`);
    console.log(`  出处：${PROMO_SOURCES[c.source].title} ${PROMO_SOURCES[c.source].url}`);
}
console.log('\n提醒：这是按公开规则做的预检，后台提报页显示的「最高促销价格」和报错提示优先。');
process.exit(r.summary.verdict === 'blocked' ? 1 : 0);
