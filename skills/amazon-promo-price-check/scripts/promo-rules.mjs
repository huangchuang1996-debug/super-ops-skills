// 由 TypeScript 版本转写的零依赖 JS 版本（Node 22/24 直接运行）。规则来源见 PROMO_SOURCES，核对日 2026-11-04。
/**
 * 促销报错自查（/tools/promo-error-check）纯计算库。
 *
 * 只按用户自己填的价格和评分，对照亚马逊公开的促销资格规则做预检：
 * 秒杀（Lightning Deal）、Z 划算（Best Deal）、Prime 专享折扣（PED）、优惠券。
 * 结果不等于后台审核结果；后台提报页显示的「最高促销价格」和报错提示永远优先。
 * 不含 React，浏览器与 node 测试共用同一份代码。规则来源见 PROMO_SOURCES，核对日 2026-11-04。
 */
export const PROMO_CHECK_VERSION = 'promo-error-check-v0.1';
export const PROMO_TYPES = ['lightning_deal', 'best_deal', 'ped', 'coupon'];
export const MARKETPLACES = ['US', 'CA', 'UK', 'DE', 'FR', 'IT', 'ES', 'other'];
/** 规则出处。页面底部逐条列出，每条检查结果都带 source。 */
export const PROMO_SOURCES = {
    holiday2026: {
        title: '亚马逊全球开店：2026 亚马逊购物季促销活动费用与资格一览',
        url: 'https://gs.amazon.cn/news/news-brand-260708',
        note: '美国/加拿大站：促销价 ≤ 最近 60 天最低销售价，且比最近 30 天最低销售价至少再低 5%；欧洲五国只看 30 天那条。最低价包含过往促销价、优惠券和价格折扣；Prime 会员大促的促销价不计入回溯期。',
    },
    refprice2026: {
        title: '亚马逊全球开店：5/18 日起参考价格要求更新',
        url: 'https://gs.amazon.cn/news/news-notices-260508',
        note: '美国/英国站 4-23 起 List Price 要有成交或外部零售价验证；5-18 起 90 天里一半以上时间低于非促销中位价时，Was Price 按全部成交（含促销）计算。促销、优惠券、价格折扣都需比参考价有最低折扣。',
    },
    coupon2024: {
        title: '亚马逊全球开店：2024 年 11 月亚马逊优惠券提报政策更新',
        url: 'https://gs.amazon.cn/zhishi/article-250317-1',
        note: '卖家反馈 ≥ 3.5；1–4 条评论 ≥ 2.5 星，5 条以上 ≥ 3 星；折扣为现价 5%–50%；需有历史售价，现价 ≤ 历史售价 × 130%，券后净价 ≤ 历史售价 × 95%。新品、4 星以上且至少 5 条评论的 ASIN 免除历史售价要求。法国站改用近 30 天最低价，净价至少低 2%。',
    },
    pedRules: {
        title: '亚马逊：Prime 专享折扣（PED）要求',
        url: 'https://go.amazonsellerservices.com/PED-CN',
        note: '商品 ≥ 3.5 星或无评分；比非会员非促销价至少低 20%、至多 80%；比参考价至少低 15%；低于过去 30 天最低价；有卖家评分时需 ≥ 4 星。',
    },
    dealsBasics: {
        title: 'Sell on Amazon：Guide to running seller promotions, coupons, and deals',
        url: 'https://sell.amazon.com/blog/seller-promotions',
        note: '秒杀和 Z 划算需要专业销售计划、卖家整体评分至少 4 星，只有被选中的商品可以报秒杀。',
    },
    bfcmForum2026: {
        title: 'Surinch：黑五网一 Deal 提报延到 11 月 13 日（引用 Seller Forums 社区经理置顶帖，2026-10-26 核对）',
        url: 'https://surinch.com/resources/amazon-bfcm-deal-deadline-extended-nov-13-2026',
        note: '2026 美国站黑五网一最低折扣：秒杀比参考价低 20%，Z 划算和 Prime 专享折扣低 15%，优惠券低 5%。',
    },
};
/** 默认「比参考价至少低多少」（2026 美国站黑五网一口径）。后台提示不同就以后台为准，可在表单里改。 */
export const DEFAULT_MIN_REF_DISCOUNT_PCT = {
    lightning_deal: 20,
    best_deal: 15,
    ped: 15,
};
export const PED_MIN_DISCOUNT_PCT = 20;
export const PED_MAX_DISCOUNT_PCT = 80;
export const COUPON_MIN_PCT = 5;
export const COUPON_MIN_PCT_FR = 2;
export const COUPON_MAX_PCT = 50;
export const PROMO_TYPE_LABEL = {
    lightning_deal: '秒杀（Lightning Deal）',
    best_deal: 'Z 划算（Best Deal）',
    ped: 'Prime 专享折扣（PED）',
    coupon: '优惠券（Coupon）',
};
export const STATUS_LABEL = { pass: '通过', fail: '会报错', warn: '有风险', unknown: '缺数据' };
const US_CA = new Set(['US', 'CA']);
const EU5 = new Set(['UK', 'DE', 'FR', 'IT', 'ES']);
/** 价格上限向下取到分，金额要求向上取到分，避免「差一分钱」被判通过。 */
export const floorCents = (n) => Math.floor(n * 100 + 1e-6) / 100;
export const ceilCents = (n) => Math.ceil(n * 100 - 1e-6) / 100;
const money = (n) => n.toFixed(2);
const isNum = (v) => typeof v === 'number' && Number.isFinite(v);
const positive = (v) => isNum(v) && v > 0;
function validate(input) {
    const bad = [];
    if (!PROMO_TYPES.includes(input.promoType))
        bad.push('promoType');
    if (!MARKETPLACES.includes(input.marketplace))
        bad.push('marketplace');
    if (!positive(input.currentPrice))
        bad.push('currentPrice');
    if (input.promoType === 'coupon') {
        if (!positive(input.couponDiscount))
            bad.push('couponDiscount');
    }
    else if (!positive(input.promoPrice)) {
        bad.push('promoPrice');
    }
    for (const k of ['referencePrice', 'wasPrice', 'lowest30', 'lowest60', 'minRefDiscountPct', 'rating', 'reviewCount', 'sellerFeedback', 'daysBelowMedian90']) {
        const v = input[k];
        if (v !== undefined && v !== null && (!isNum(v) || v < 0))
            bad.push(k);
    }
    if (isNum(input.rating) && input.rating > 5)
        bad.push('rating');
    if (isNum(input.sellerFeedback) && input.sellerFeedback > 5)
        bad.push('sellerFeedback');
    if (isNum(input.daysBelowMedian90) && input.daysBelowMedian90 > 90)
        bad.push('daysBelowMedian90');
    if (isNum(input.minRefDiscountPct) && input.minRefDiscountPct >= 100)
        bad.push('minRefDiscountPct');
    return bad;
}
export function computePromoCheck(input) {
    const bad = validate(input);
    if (bad.length)
        return { ok: false, error: { code: 'invalid_input', fields: bad } };
    const type = input.promoType;
    const mk = input.marketplace;
    const current = input.currentPrice;
    const checks = [];
    const ceilings = [];
    let minCouponDiscount = null;
    let effectivePromoPrice = null;
    if (type === 'coupon') {
        const unit = input.couponUnit === 'amount' ? 'amount' : 'percent';
        const discountAmt = unit === 'percent' ? (current * input.couponDiscount) / 100 : input.couponDiscount;
        const discountPct = (discountAmt / current) * 100;
        const net = current - discountAmt;
        effectivePromoPrice = Math.round(net * 100) / 100;
        const isFR = mk === 'FR';
        const minPct = isFR ? COUPON_MIN_PCT_FR : COUPON_MIN_PCT;
        checks.push(discountPct + 1e-9 >= minPct && discountPct <= COUPON_MAX_PCT + 1e-9
            ? { id: 'coupon_range', title: '折扣在现价的允许区间内', status: 'pass', detail: `折扣约 ${discountPct.toFixed(1)}%（${money(discountAmt)}），区间是 ${minPct}%–${COUPON_MAX_PCT}%。`, fix: '', source: 'coupon2024' }
            : { id: 'coupon_range', title: '折扣在现价的允许区间内', status: 'fail', detail: `折扣约 ${discountPct.toFixed(1)}%，不在 ${minPct}%–${COUPON_MAX_PCT}% 之间。后台报错一般是「最小或最大折扣问题」。`, fix: `把折扣调到 ${minPct}%–${COUPON_MAX_PCT}% 之间；已经激活的券只能延长时间或加预算，改折扣要取消后重建。`, source: 'coupon2024' });
        const exempt = Boolean(input.isNewAsin) || (isNum(input.rating) && input.rating >= 4 && isNum(input.reviewCount) && input.reviewCount >= 5);
        const base = isFR ? input.lowest30 : (input.wasPrice !== undefined ? input.wasPrice : input.referencePrice);
        const baseName = isFR ? '近 30 天最低价' : '历史售价（Was Price）';
        const netFactor = isFR ? 0.98 : 0.95;
        if (exempt) {
            checks.push({ id: 'coupon_was', title: `${baseName}相关规则`, status: 'pass', detail: '新品，或 4 星以上且至少 5 条评论的 ASIN，免除历史售价那几条要求。', fix: '', source: 'coupon2024' });
        }
        else if (base === null) {
            checks.push({ id: 'coupon_was', title: `需要有${baseName}`, status: 'fail', detail: `后台显示没有${baseName}，对应报错「销售历史记录不足」。`, fix: '先用广告或价格折扣带出一些正常成交，让系统生成历史售价；取消订单、B2B、定制商品的订单不计入。', source: 'coupon2024' });
        }
        else if (!isNum(base)) {
            checks.push({ id: 'coupon_was', title: `需要有${baseName}`, status: 'unknown', detail: `没填${baseName}，下面两条没法算。`, fix: `在优惠券创建页或商品价格历史里找到${baseName}后再填。`, source: 'coupon2024' });
        }
        else {
            const maxCurrent = floorCents(base * 1.3);
            checks.push(current <= maxCurrent + 1e-9
                ? { id: 'coupon_current_cap', title: `现价不超过${baseName}的 130%`, status: 'pass', detail: `现价 ${money(current)} ≤ ${money(maxCurrent)}。`, fix: '', source: 'coupon2024' }
                : { id: 'coupon_current_cap', title: `现价不超过${baseName}的 130%`, status: 'fail', detail: `现价 ${money(current)} 高于 ${money(base)} × 130% = ${money(maxCurrent)}，对应报错「降低您的商品价格以符合此优惠券的要求」。`, fix: `把售价降到 ${money(maxCurrent)} 或更低，价格生效后再建券。`, source: 'coupon2024' });
            const maxNet = floorCents(base * netFactor);
            ceilings.push({ id: 'coupon_net', label: `券后净价上限（${baseName} × ${Math.round(netFactor * 100)}%）`, value: maxNet, source: 'coupon2024' });
            minCouponDiscount = Math.max(0, ceilCents(current - maxNet));
            checks.push(net <= maxNet + 1e-9
                ? { id: 'coupon_net', title: `券后净价比${baseName}低 ${isFR ? 2 : 5}% 以上`, status: 'pass', detail: `净价 ${money(net)} ≤ ${money(maxNet)}。`, fix: '', source: 'coupon2024' }
                : { id: 'coupon_net', title: `券后净价比${baseName}低 ${isFR ? 2 : 5}% 以上`, status: 'fail', detail: `净价 ${money(current)} − ${money(discountAmt)} = ${money(net)}，要求不高于 ${money(maxNet)}，对应报错「提高优惠券折扣以符合此优惠券的要求」。`, fix: `折扣至少提高到 ${money(minCouponDiscount)}（约 ${((minCouponDiscount / current) * 100).toFixed(1)}%），再确认没有超过 ${COUPON_MAX_PCT}%。`, source: 'coupon2024' });
        }
        const rc = input.reviewCount;
        const rt = input.rating;
        if (!isNum(rc) || rc === 0) {
            checks.push(isNum(rc)
                ? { id: 'coupon_rating', title: '商品评分', status: 'pass', detail: '0 条评论也可以报券。', fix: '', source: 'coupon2024' }
                : { id: 'coupon_rating', title: '商品评分', status: 'unknown', detail: '没填评论数和评分。', fix: '1–4 条评论要 ≥ 2.5 星，5 条以上要 ≥ 3 星。', source: 'coupon2024' });
        }
        else {
            const need = rc >= 5 ? 3 : 2.5;
            checks.push(!isNum(rt)
                ? { id: 'coupon_rating', title: '商品评分', status: 'unknown', detail: `有 ${rc} 条评论，但没填评分。`, fix: `需要 ≥ ${need} 星。`, source: 'coupon2024' }
                : rt + 1e-9 >= need
                    ? { id: 'coupon_rating', title: '商品评分', status: 'pass', detail: `${rc} 条评论、${rt} 星，要求 ≥ ${need} 星。`, fix: '', source: 'coupon2024' }
                    : { id: 'coupon_rating', title: '商品评分', status: 'fail', detail: `${rc} 条评论、${rt} 星，低于 ${need} 星。`, fix: '评分不够时券会被拒，激活后评分掉下去也会被停用；先处理差评原因。', source: 'coupon2024' });
        }
        pushSellerFeedback(checks, input.sellerFeedback, 3.5, 'coupon2024');
    }
    else {
        const promo = input.promoPrice;
        effectivePromoPrice = promo;
        checks.push(promo < current
            ? { id: 'below_current', title: '促销价低于当前售价', status: 'pass', detail: `${money(promo)} < ${money(current)}。`, fix: '', source: 'holiday2026' }
            : { id: 'below_current', title: '促销价低于当前售价', status: 'fail', detail: `促销价 ${money(promo)} 不低于当前售价 ${money(current)}。`, fix: '促销价要低于当前售价。', source: 'holiday2026' });
        if (type !== 'ped') {
            const rec = input.hasDealRecommendation;
            checks.push(rec === true
                ? { id: 'deal_invite', title: 'Deals 页有这个商品的推荐', status: 'pass', detail: '秒杀和 Z 划算只能给系统推荐的商品创建。', fix: '', source: 'dealsBasics' }
                : rec === false
                    ? { id: 'deal_invite', title: 'Deals 页有这个商品的推荐', status: 'fail', detail: '没有推荐就建不了秒杀 / Z 划算，这不是填错了什么。', fix: '推荐每周更新，可以每周再看；这次改报 Prime 专享折扣或优惠券。', source: 'dealsBasics' }
                    : { id: 'deal_invite', title: 'Deals 页有这个商品的推荐', status: 'unknown', detail: '没确认推荐情况。', fix: '路径：卖家平台 → 广告 → 秒杀 → 创建新促销，看商品在不在推荐列表里。', source: 'dealsBasics' });
        }
        const minPct = isNum(input.minRefDiscountPct) ? input.minRefDiscountPct : DEFAULT_MIN_REF_DISCOUNT_PCT[type];
        const ref = input.referencePrice;
        if (ref === null) {
            checks.push({ id: 'ref_exists', title: '有参考价', status: 'fail', detail: '后台显示没有参考价。缺参考价是促销状态变成「需要注意」的常见原因之一。', fix: '参考价来自已验证的 List Price 或 90 天成交中位价；List Price 要有亚马逊推荐报价成交或其他零售商的同价记录，不要随手填高。', source: 'refprice2026' });
        }
        else if (!isNum(ref)) {
            checks.push({ id: 'ref_exists', title: '有参考价', status: 'unknown', detail: '没填参考价，最低折扣那条没法算。', fix: '在提报页或价格折扣页看系统给的参考价。', source: 'refprice2026' });
        }
        else {
            const cap = floorCents(ref * (1 - minPct / 100));
            ceilings.push({ id: 'ref', label: `参考价 ${money(ref)} × (1 − ${minPct}%)`, value: cap, source: type === 'ped' && !isNum(input.minRefDiscountPct) ? 'pedRules' : 'bfcmForum2026' });
            checks.push(promo <= cap + 1e-9
                ? { id: 'ref_discount', title: `比参考价至少低 ${minPct}%`, status: 'pass', detail: `${money(promo)} ≤ ${money(cap)}。`, fix: '', source: 'bfcmForum2026' }
                : { id: 'ref_discount', title: `比参考价至少低 ${minPct}%`, status: 'fail', detail: `${money(promo)} 高于 ${money(cap)}。`, fix: `把促销价降到 ${money(cap)} 或更低；后台提示的最低折扣不是 ${minPct}% 时，把表单里的最低折扣改成后台的数字再算。`, source: 'bfcmForum2026' });
        }
        const l30 = input.lowest30;
        const l60 = input.lowest60;
        const lookback30 = input.peakEvent && (US_CA.has(mk) || EU5.has(mk));
        if (!isNum(l30)) {
            checks.push({ id: 'low30', title: lookback30 ? '比最近 30 天最低价再低 5%' : '不高于最近 30 天最低价', status: 'unknown', detail: '没填最近 30 天最低价。', fix: '30 天最低价包含秒杀、Z 划算、PED、价格折扣和优惠券的成交价，也包含同一 Listing 上其他卖家的价格。', source: 'holiday2026' });
        }
        else {
            const cap30 = lookback30 ? floorCents(l30 * 0.95) : (type === 'ped' ? floorCents(l30 - 0.01) : floorCents(l30));
            const title30 = lookback30 ? '比最近 30 天最低价再低 5%' : (type === 'ped' ? '低于最近 30 天最低价' : '不高于最近 30 天最低价');
            ceilings.push({ id: 'low30', label: lookback30 ? `30 天最低价 ${money(l30)} × 95%` : `30 天最低价 ${money(l30)}`, value: cap30, source: lookback30 ? 'holiday2026' : 'pedRules' });
            checks.push(promo <= cap30 + 1e-9
                ? { id: 'low30', title: title30, status: 'pass', detail: `${money(promo)} ≤ ${money(cap30)}。`, fix: '', source: lookback30 ? 'holiday2026' : 'pedRules' }
                : { id: 'low30', title: title30, status: 'fail', detail: `${money(promo)} 高于 ${money(cap30)}。最常见的原因是最近 30 天里开过券或降过价，把最低价压低了。`, fix: `促销价降到 ${money(cap30)} 或更低；大促前 1 个月内，别用比大促价更低的价格去做别的促销。`, source: lookback30 ? 'holiday2026' : 'pedRules' });
            if (!lookback30 && type !== 'ped') {
                checks.push({ id: 'nonpeak_note', title: '日常（非大促）秒杀的回溯规则', status: 'warn', detail: '官方大促公告只写了旺季的 60/30 天规则。日常活动的最高促销价同样参考近期最低价，但具体折扣要求以提报页为准。', fix: '以提报页显示的「最高促销价格」为准。', source: 'refprice2026' });
            }
        }
        if (input.peakEvent && US_CA.has(mk)) {
            if (!isNum(l60)) {
                checks.push({ id: 'low60', title: '不高于最近 60 天最低价', status: 'unknown', detail: '美国/加拿大站大促还要看 60 天最低价，没填。', fix: '把最近 60 天里最低的一笔成交价（含促销、优惠券）填进来。', source: 'holiday2026' });
            }
            else {
                const cap60 = floorCents(l60);
                ceilings.push({ id: 'low60', label: `60 天最低价 ${money(l60)}`, value: cap60, source: 'holiday2026' });
                checks.push(promo <= cap60 + 1e-9
                    ? { id: 'low60', title: '不高于最近 60 天最低价', status: 'pass', detail: `${money(promo)} ≤ ${money(cap60)}。`, fix: '', source: 'holiday2026' }
                    : { id: 'low60', title: '不高于最近 60 天最低价', status: 'fail', detail: `${money(promo)} 高于 60 天最低价 ${money(cap60)}。大促前临时涨价再打折，会卡在这一条。`, fix: `促销价降到 ${money(cap60)} 或更低。`, source: 'holiday2026' });
            }
        }
        if (type === 'ped') {
            const pct = ((current - promo) / current) * 100;
            checks.push(pct + 1e-9 >= PED_MIN_DISCOUNT_PCT && pct <= PED_MAX_DISCOUNT_PCT + 1e-9
                ? { id: 'ped_vs_current', title: `比非会员价低 ${PED_MIN_DISCOUNT_PCT}%–${PED_MAX_DISCOUNT_PCT}%`, status: 'pass', detail: `折扣约 ${pct.toFixed(1)}%。`, fix: '', source: 'pedRules' }
                : { id: 'ped_vs_current', title: `比非会员价低 ${PED_MIN_DISCOUNT_PCT}%–${PED_MAX_DISCOUNT_PCT}%`, status: 'fail', detail: `折扣约 ${pct.toFixed(1)}%，不在 ${PED_MIN_DISCOUNT_PCT}%–${PED_MAX_DISCOUNT_PCT}% 之间。`, fix: `促销价设在 ${money(ceilCents(current * (1 - PED_MAX_DISCOUNT_PCT / 100)))} 到 ${money(floorCents(current * (1 - PED_MIN_DISCOUNT_PCT / 100)))} 之间（最高 ${money(floorCents(current * (1 - PED_MIN_DISCOUNT_PCT / 100)))}）。`, source: 'pedRules' });
            ceilings.push({ id: 'ped_current', label: `非会员价 ${money(current)} × (1 − ${PED_MIN_DISCOUNT_PCT}%)`, value: floorCents(current * (1 - PED_MIN_DISCOUNT_PCT / 100)), source: 'pedRules' });
            const rt = input.rating;
            checks.push(!isNum(rt)
                ? { id: 'ped_rating', title: '商品 ≥ 3.5 星或无评分', status: 'unknown', detail: '没填商品评分（无评分可以报）。', fix: '', source: 'pedRules' }
                : rt === 0 || rt + 1e-9 >= 3.5
                    ? { id: 'ped_rating', title: '商品 ≥ 3.5 星或无评分', status: 'pass', detail: rt === 0 ? '无评分。' : `${rt} 星。`, fix: '', source: 'pedRules' }
                    : { id: 'ped_rating', title: '商品 ≥ 3.5 星或无评分', status: 'fail', detail: `${rt} 星，低于 3.5。`, fix: '评分不够时 PED 报不上，改用其他引流方式。', source: 'pedRules' });
        }
        pushSellerFeedback(checks, input.sellerFeedback, 4, type === 'ped' ? 'pedRules' : 'dealsBasics');
    }
    const d = input.daysBelowMedian90;
    if (isNum(d) && d > 45 && (mk === 'US' || mk === 'UK')) {
        checks.push({ id: 'was_drift', title: '参考价会不会被拉低', status: 'warn', detail: `过去 90 天有 ${d} 天低于平时价，超过一半。5-18 起这种情况下 Was Price 会把促销成交也算进去，参考价会往下走，以后促销能报的价格也跟着变低。`, fix: '大促之外少做长期降价；促销状态出现「需要注意」时先看参考价有没有变。', source: 'refprice2026' });
    }
    let maxAllowedPrice = null;
    let bindingCeiling = null;
    for (const c of ceilings) {
        if (maxAllowedPrice === null || c.value < maxAllowedPrice) {
            maxAllowedPrice = c.value;
            bindingCeiling = c.label;
        }
    }
    const count = (s) => checks.filter((c) => c.status === s).length;
    const fail = count('fail');
    const unknown = count('unknown');
    return {
        ok: true,
        result: {
            version: PROMO_CHECK_VERSION,
            promoType: type,
            marketplace: mk,
            checks,
            ceilings,
            maxAllowedPrice,
            bindingCeiling,
            minCouponDiscount,
            effectivePromoPrice,
            summary: { fail, warn: count('warn'), unknown, pass: count('pass'), verdict: fail > 0 ? 'blocked' : unknown > 0 ? 'check_more' : 'ready' },
        },
    };
}
function pushSellerFeedback(checks, v, need, source) {
    if (!isNum(v)) {
        checks.push({ id: 'seller_feedback', title: `卖家反馈评分 ≥ ${need}`, status: 'unknown', detail: '没填卖家反馈评分（还没有评分的卖家一般不受这条限制）。', fix: '', source });
        return;
    }
    checks.push(v + 1e-9 >= need
        ? { id: 'seller_feedback', title: `卖家反馈评分 ≥ ${need}`, status: 'pass', detail: `${v} 分。`, fix: '', source }
        : { id: 'seller_feedback', title: `卖家反馈评分 ≥ ${need}`, status: 'fail', detail: `${v} 分，低于 ${need}。`, fix: '账号层面的评分问题，促销设置改不了，先处理差评和订单缺陷。', source });
}
export function verdictText(r) {
    const name = PROMO_TYPE_LABEL[r.promoType];
    if (r.summary.verdict === 'blocked')
        return `${name}按你填的数据有 ${r.summary.fail} 条会报错，先按下面的改法处理。`;
    if (r.summary.verdict === 'check_more')
        return `${name}已填的条件都过了，还有 ${r.summary.unknown} 条缺数据，补齐再判断。`;
    return `${name}按你填的数据没有发现会报错的条件。提交后仍以后台审核为准。`;
}
/** 埋点只报档位，不报价格。 */
export function resultBucket(r) {
    return r.summary.verdict === 'blocked' ? 'has_fail' : r.summary.verdict === 'check_more' ? 'missing_data' : 'all_pass';
}
/** 常见后台报错对照：原文 → 原因 → 改法。页面静态展示，也是 SEO 正文。 */
export const COMMON_ERRORS = [
    { message: '销售历史记录不足 / ASIN 没有足够的销售历史记录', promo: '优惠券', cause: 'ASIN 没有历史售价（Was Price）。', fix: '先通过广告或价格折扣产生正常成交；新品和 4 星以上且至少 5 条评论的 ASIN 不受这条限制。', source: 'coupon2024' },
    { message: '降低您的商品价格以符合此优惠券的要求', promo: '优惠券', cause: '现价超过历史售价的 130%。', fix: '按报错给的建议价下调售价，价格生效后再建券。', source: 'coupon2024' },
    { message: '提高优惠券折扣以符合此优惠券的要求', promo: '优惠券', cause: '券后净价没有比历史售价低满 5%。', fix: '按报错提示提高折扣；已激活的券改不了折扣，要取消重建。', source: 'coupon2024' },
    { message: '最小或最大折扣问题', promo: '优惠券', cause: '折扣低于现价的 5% 或高于 50%（法国站下限 2%）。', fix: '把折扣调回区间内，等约 4 小时系统解除限制。', source: 'coupon2024' },
    { message: '促销状态「需要注意」', promo: '秒杀 / Z 划算 / PED', cause: '常见三类：缺参考价、促销价不符合要求、库存低于设置数量。', fix: '打开促销详情看红字项逐条改；大促前两周每天看一次「需要注意」。', source: 'refprice2026' },
    { message: '促销价高于最高促销价格', promo: '秒杀 / Z 划算 / PED', cause: '最高促销价格取参考价折后价、30 天最低价折后价、60 天最低价（美加大促）和其他卖家最低价里最低的那个。', fix: '先找出是哪一条压低了上限，最常见的是最近开过券或降过价。', source: 'holiday2026' },
    { message: '划线价 / 参考价消失', promo: '所有促销', cause: '4-23 起 List Price 要有成交或外部零售价验证；5-18 起长期低价会把促销成交算进 Was Price。', fix: '不要填没有依据的 List Price；减少大促之外的长期降价。', source: 'refprice2026' },
    { message: '没有秒杀推荐 / 找不到可报商品', promo: '秒杀 / Z 划算', cause: '秒杀和 Z 划算是系统推荐制，不是条件不够填错了。', fix: '推荐每周更新；这次改报 PED 或优惠券。', source: 'dealsBasics' },
];
export const PROMO_DEMO = {
    marketplace: 'US',
    promoType: 'ped',
    peakEvent: true,
    currentPrice: 29.99,
    promoPrice: 25.49,
    referencePrice: 29.99,
    lowest30: 27.99,
    lowest60: 26.99,
    rating: 4.4,
    reviewCount: 38,
    sellerFeedback: 4.8,
    daysBelowMedian90: 20,
};
