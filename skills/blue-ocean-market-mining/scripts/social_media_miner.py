"""
社交媒体内容挖掘脚本 (Social Media Miner)
==========================================

对应原系统的social_media_mining技能，从社媒UGC内容挖掘用户真实需求。

支持的平台：
- 国际: YouTube, TikTok, Instagram, Twitter/X
- 国内: 小红书(Xiaohongshu), 抖音(Douyin), B站(Bilibili)

核心能力：
1. 内容筛选与评估
2. 商品需求识别
3. 评论需求挖掘
4. 品牌真空判断
5. 跨平台需求验证
"""

import re
from typing import Dict, List, Optional
from collections import Counter


class SocialMediaMiner:
    """社交媒体内容挖掘器"""

    # 平台特征
    PLATFORMS = {
        "youtube": {
            "name_zh": "YouTube",
            "market": "international",
            "content_types": ["vlog", "教程", "测评", "种草"],
            "ideal_follower_range": "10万-50万",
            "analysis_method": "视频字幕 + 评论",
        },
        "tiktok": {
            "name_zh": "TikTok",
            "market": "international",
            "content_types": ["短视频", "种草", "挑战"],
            "ideal_follower_range": "1万-100万",
            "analysis_method": "视频描述 + 评论",
        },
        "xiaohongshu": {
            "name_zh": "小红书",
            "market": "domestic",
            "content_types": ["笔记", "测评", "种草", "教程"],
            "ideal_follower_range": "1万-50万",
            "analysis_method": "图文内容 + 评论",
        },
        "douyin": {
            "name_zh": "抖音",
            "market": "domestic",
            "content_types": ["短视频", "直播", "带货"],
            "ideal_follower_range": "10万-100万",
            "analysis_method": "视频字幕 + 评论 + 商品挂车",
        },
    }

    # 需求信号关键词（评论中的真实需求信号）
    DEMAND_SIGNAL_PATTERNS = {
        "strong_purchase_intent": {
            "name_zh": "强购买意图",
            "patterns": [
                r"求链接", r"求同款", r"求购买",
                r"哪里买", r"在哪买", r"怎么买",
                r"link\?", r"where to buy",
                r"i need this", r"need one",
            ],
            "weight": 3,
        },
        "unsatisfied_need": {
            "name_zh": "未满足需求",
            "patterns": [
                r"有没有人知道", r"有没有推荐",
                r"找不到", r"找不到好用的",
                r"anyone know", r"recommend",
                r"any good", r"looking for",
            ],
            "weight": 2,
        },
        "replacement_need": {
            "name_zh": "替换需求",
            "patterns": [
                r"替代品.*", r"平替",
                r"代替", r"换",
                r"alternative", r"instead of",
                r"replace", r"better than",
            ],
            "weight": 3,
        },
        "validation_signal": {
            "name_zh": "市场空白信号",
            "patterns": [
                r"终于找到", r"终于找到了",
                r"等了好久",
                r"finally found", r"finally",
                r"long time", r"been waiting",
            ],
            "weight": 2,
        },
        "complaint_signal": {
            "name_zh": "抱怨信号",
            "patterns": [
                r"不好用", r"太差", r"气死",
                r"踩雷", r"失望",
                r"terrible", r"awful", r"hate",
                r"waste", r"regret",
            ],
            "weight": 2,
        },
    }

    # 品类识别关键词
    CATEGORY_KEYWORDS = {
        "fitness": {
            "name_zh": "健身用品",
            "international_keywords": [
                "yoga mat", "resistance band", "foam roller",
                "grip socks", "pilates ring", "workout set",
                "exercise", "fitness", "gym",
            ],
            "domestic_keywords": [
                "瑜伽垫", "阻力带", "泡沫轴",
                "健身", "运动", "普拉提",
            ],
        },
        "beauty": {
            "name_zh": "美妆",
            "international_keywords": [
                "lipstick", "foundation", "mascara",
                "skincare", "serum", "moisturizer",
                "makeup", "beauty",
            ],
            "domestic_keywords": [
                "口红", "粉底", "睫毛膏",
                "护肤", "精华", "面霜",
                "美妆", "化妆",
            ],
        },
        "home": {
            "name_zh": "家居用品",
            "international_keywords": [
                "kitchen tool", "organizer", "storage",
                "cleaning", "home decor", "candle",
                "household",
            ],
            "domestic_keywords": [
                "厨房用品", "收纳", "整理",
                "清洁", "家居装饰", "香薰",
            ],
        },
        "pet": {
            "name_zh": "宠物用品",
            "international_keywords": [
                "dog toy", "cat toy", "pet bed",
                "pet feeder", "pet grooming",
                "pet", "puppy", "kitten",
            ],
            "domestic_keywords": [
                "狗玩具", "猫玩具", "宠物床",
                "宠物喂食器", "宠物美容",
                "宠物", "喵", "汪",
            ],
        },
    }

    def __init__(self, market: str = "international"):
        self.market = market
        self.platform = None

    def set_platform(self, platform: str) -> None:
        """设置分析平台"""
        if platform not in self.PLATFORMS:
            raise ValueError(f"不支持的平台: {platform}")
        self.platform = platform

    def mine_content_demands(
        self,
        contents: List[Dict],
        target_category: Optional[str] = None,
    ) -> Dict:
        """
        从内容集合中挖掘商品需求

        :param contents: 内容列表，每项包含text/source/engagement
        :param target_category: 目标品类（可选，用于过滤）
        """
        if not self.platform:
            raise ValueError("请先调用 set_platform() 设置分析平台")

        platform_info = self.PLATFORMS[self.platform]

        results = {
            "platform": self.platform,
            "platform_name": platform_info["name_zh"],
            "total_contents_analyzed": len(contents),
            "identified_products": [],
            "demand_signals": {},
            "brand_vacuum_indicators": [],
            "category_signals": {},
        }

        # 1. 内容质量筛选
        qualified_contents = self._filter_quality_contents(contents)
        results["qualified_contents_count"] = len(qualified_contents)

        # 2. 商品/品类提及识别
        all_texts = [c.get("text", "") for c in qualified_contents]
        for category_key, category_info in self.CATEGORY_KEYWORDS.items():
            if target_category and category_key != target_category:
                continue

            keywords = category_info["international_keywords"] if self.market == "international" else category_info["domestic_keywords"]

            matches = []
            for text in all_texts:
                for kw in keywords:
                    if kw.lower() in text.lower():
                        matches.append({"keyword": kw, "context": text[:100]})

            if matches:
                results["category_signals"][category_key] = {
                    "name_zh": category_info["name_zh"],
                    "mentions": len(matches),
                    "examples": matches[:3],
                }

        # 3. 需求信号识别
        for signal_type, signal_info in self.DEMAND_SIGNAL_PATTERNS.items():
            matches = []
            for content in qualified_contents:
                text = content.get("text", "")
                for pattern in signal_info["patterns"]:
                    if re.search(pattern, text, re.IGNORECASE):
                        matches.append(
                            {
                                "text_snippet": text[:150],
                                "source": content.get("source", ""),
                                "engagement": content.get("engagement", {}),
                            }
                        )

            results["demand_signals"][signal_type] = {
                "name_zh": signal_info["name_zh"],
                "weight": signal_info["weight"],
                "count": len(matches),
                "weighted_score": len(matches) * signal_info["weight"],
                "examples": matches[:3],
            }

        # 4. 品牌真空识别
        results["brand_vacuum_indicators"] = self._detect_brand_vacuum(
            qualified_contents
        )

        return results

    def _filter_quality_contents(
        self, contents: List[Dict], min_engagement_rate: float = 3.0
    ) -> List[Dict]:
        """筛选优质内容"""
        qualified = []
        for content in contents:
            followers = content.get("creator_followers", 0)
            engagement = content.get("engagement", {})
            views = engagement.get("views", 0)
            likes = engagement.get("likes", 0)
            comments = engagement.get("comments", 0)

            # 计算互动率
            if followers > 0:
                engagement_rate = ((likes + comments) / followers) * 100
            elif views > 0:
                engagement_rate = ((likes + comments) / views) * 100
            else:
                engagement_rate = 0

            # 筛选标准
            if (
                engagement_rate >= min_engagement_rate
                or views >= 10000
                or likes >= 100
            ):
                content["engagement_rate"] = engagement_rate
                qualified.append(content)

        return qualified

    def _detect_brand_vacuum(self, contents: List[Dict]) -> List[Dict]:
        """检测品牌真空信号"""
        # 简单规则：统计品类词 vs 品牌词的提及频次
        brand_mentions = Counter()
        category_mentions = Counter()

        # 简单品牌识别（首字母大写 + 长度合理的词）
        brand_pattern = re.compile(r"\b[A-Z][a-zA-Z]{2,}\b")

        # 常见品类词
        category_words = set()
        for cat_info in self.CATEGORY_KEYWORDS.values():
            keywords = (
                cat_info["international_keywords"]
                if self.market == "international"
                else cat_info["domestic_keywords"]
            )
            for kw in keywords:
                category_words.add(kw.lower())

        for content in contents:
            text = content.get("text", "")

            # 找品牌词
            potential_brands = brand_pattern.findall(text)
            for brand in potential_brands:
                # 排除品类词
                if brand.lower() not in category_words and len(brand) > 2:
                    brand_mentions[brand] += 1

            # 找品类词
            words = text.lower().split()
            for word in words:
                if word in category_words:
                    category_mentions[word] += 1

        # 计算品牌提及占比
        total_brand = sum(brand_mentions.values())
        total_category = sum(category_mentions.values())
        total = total_brand + total_category

        brand_ratio = (total_brand / total * 100) if total > 0 else 0

        # 判断真空度
        if brand_ratio < 15:
            vacuum_level = "extreme"
            opportunity = "极大"
        elif brand_ratio < 35:
            vacuum_level = "high"
            opportunity = "高"
        elif brand_ratio < 60:
            vacuum_level = "moderate"
            opportunity = "中等"
        else:
            vacuum_level = "low"
            opportunity = "低"

        return [
            {
                "indicator": "品类词 vs 品牌词提及比例",
                "brand_mention_count": total_brand,
                "category_mention_count": total_category,
                "brand_ratio_pct": round(brand_ratio, 2),
                "vacuum_level": vacuum_level,
                "opportunity_level": opportunity,
                "top_brand_mentions": brand_mentions.most_common(5),
                "top_category_mentions": category_mentions.most_common(5),
                "conclusion": (
                    f"品牌提及仅占{brand_ratio:.1f}%，{opportunity}品牌建立机会。"
                    if vacuum_level in ["extreme", "high"]
                    else f"品牌提及占{brand_ratio:.1f}%，市场品牌化程度相对成熟。"
                ),
            }
        ]

    def cross_platform_validation(
        self, category_keyword: str, platforms_results: Dict[str, Dict]
    ) -> Dict:
        """
        跨平台需求验证
        检查同一品类在多平台的需求信号一致性
        """
        validation = {
            "category": category_keyword,
            "platforms_analyzed": list(platforms_results.keys()),
            "platform_signals": {},
            "consistency_score": 0,
            "recommendation": "",
        }

        # 汇总各平台信号
        for platform, result in platforms_results.items():
            if result.get("success"):
                signals = result.get("demand_signals", {})
                total_weighted = sum(
                    s.get("weighted_score", 0)
                    for s in signals.values()
                    if isinstance(s, dict)
                )
                validation["platform_signals"][platform] = {
                    "demand_strength": total_weighted,
                    "platform_name": self.PLATFORMS.get(platform, {}).get("name_zh", platform),
                }

        # 计算一致性
        active_platforms = [
            p
            for p, sig in validation["platform_signals"].items()
            if sig["demand_strength"] > 0
        ]

        consistency = len(active_platforms) / max(len(platforms_results), 1) * 100
        validation["consistency_score"] = round(consistency, 2)

        if consistency >= 75:
            validation["recommendation"] = (
                "✅ 需求信号在多个平台一致，蓝海机会可信度高"
            )
        elif consistency >= 50:
            validation["recommendation"] = (
                "⚠️ 部分平台有需求信号，建议深入挖掘"
            )
        else:
            validation["recommendation"] = (
                "❌ 需求信号仅在单一平台，谨慎决策"
            )

        return validation

    def extract_high_value_comments(self, comments: List[str], top_n: int = 20) -> Dict:
        """提取高价值评论"""
        high_value = []

        for comment in comments:
            value_score = 0
            matched_signals = []

            for signal_type, signal_info in self.DEMAND_SIGNAL_PATTERNS.items():
                for pattern in signal_info["patterns"]:
                    if re.search(pattern, comment, re.IGNORECASE):
                        value_score += signal_info["weight"]
                        matched_signals.append(signal_info["name_zh"])
                        break

            if value_score > 0:
                high_value.append(
                    {
                        "comment": comment[:200],
                        "value_score": value_score,
                        "matched_signals": matched_signals,
                    }
                )

        # 按价值分数排序
        high_value.sort(key=lambda x: x["value_score"], reverse=True)

        return {
            "total_comments": len(comments),
            "high_value_count": len(high_value),
            "top_high_value_comments": high_value[:top_n],
            "demand_distribution": self._count_signals(high_value),
        }

    def _count_signals(self, comments: List[Dict]) -> Dict:
        """统计信号分布"""
        signal_counter = Counter()
        for c in comments:
            for signal in c.get("matched_signals", []):
                signal_counter[signal] += 1

        return dict(signal_counter)

    def identify_creator_persona(
        self, content: Dict, creator_info: Dict
    ) -> Dict:
        """识别创作者人设（用于品牌设计参考）"""
        # 简化的画像提取
        followers = creator_info.get("followers", 0)
        content_style = content.get("style", "")
        target_audience = content.get("target_audience", "")

        persona = {
            "creator_name": creator_info.get("name", ""),
            "follower_count": followers,
            "follower_tier": (
                "头部" if followers > 500000
                else "腰部" if followers > 50000
                else "尾部" if followers > 5000
                else "素人"
            ),
            "content_style": content_style,
            "target_audience": target_audience,
            "engagement_quality": (
                "high" if content.get("engagement_rate", 0) > 5
                else "medium" if content.get("engagement_rate", 0) > 2
                else "low"
            ),
        }

        return persona


# 顶层便捷接口
def mine_youtube_demands(contents: List[Dict], target_category: Optional[str] = None) -> Dict:
    """YouTube内容挖掘顶层接口"""
    miner = SocialMediaMiner(market="international")
    miner.set_platform("youtube")
    return miner.mine_content_demands(contents, target_category)


def mine_tiktok_demands(contents: List[Dict], target_category: Optional[str] = None) -> Dict:
    """TikTok内容挖掘顶层接口"""
    miner = SocialMediaMiner(market="international")
    miner.set_platform("tiktok")
    return miner.mine_content_demands(contents, target_category)


def mine_xhs_demands(contents: List[Dict], target_category: Optional[str] = None) -> Dict:
    """小红书内容挖掘顶层接口"""
    miner = SocialMediaMiner(market="domestic")
    miner.set_platform("xiaohongshu")
    return miner.mine_content_demands(contents, target_category)


def mine_douyin_demands(contents: List[Dict], target_category: Optional[str] = None) -> Dict:
    """抖音内容挖掘顶层接口"""
    miner = SocialMediaMiner(market="domestic")
    miner.set_platform("douyin")
    return miner.mine_content_demands(contents, target_category)


def extract_buyer_intent(comments: List[str], top_n: int = 20) -> Dict:
    """评论购买意图提取顶层接口"""
    miner = SocialMediaMiner()
    return miner.extract_high_value_comments(comments, top_n)


if __name__ == "__main__":
    print("=" * 60)
    print("社媒挖掘脚本测试")
    print("=" * 60)

    # 1. YouTube内容挖掘
    print("\n【测试1】YouTube普拉提内容挖掘")
    sample_contents = [
        {
            "text": "我推荐购买防滑袜grip socks，普拉提必备",
            "source": "@PilatesPrincess",
            "creator_followers": 80000,
            "engagement": {"views": 150000, "likes": 5000, "comments": 320},
        },
        {
            "text": "Looking for good grip socks for pilates class, any recommendations?",
            "source": "@FitLife",
            "creator_followers": 50000,
            "engagement": {"views": 80000, "likes": 3000, "comments": 180},
        },
        {
            "text": "终于找到了好用的普拉提防滑袜，之前买的都不行",
            "source": "@GymGirl",
            "creator_followers": 120000,
            "engagement": {"views": 200000, "likes": 8000, "comments": 450},
        },
        {
            "text": "Pilates outfit ideas for 2024 - Lululemon vs alternatives",
            "source": "@ActiveWear",
            "creator_followers": 200000,
            "engagement": {"views": 300000, "likes": 12000, "comments": 600},
        },
    ]

    result = mine_youtube_demands(sample_contents, target_category="fitness")
    print(f"平台: {result['platform_name']}")
    print(f"分析内容数: {result['total_contents_analyzed']}")
    print(f"优质内容数: {result['qualified_contents_count']}")
    print(f"品类信号: {result['category_signals']}")
    print(f"品牌真空: {result['brand_vacuum_indicators'][0]['conclusion']}")

    # 2. 评论购买意图提取
    print("\n【测试2】评论购买意图提取")
    sample_comments = [
        "求链接！！！在哪里买？？",
        "这种防滑袜哪里有卖，找了好久",
        "终于找到了，一直想买grip socks",
        "穿Lululemon的还是滑，有没有不滑的",
        "这个视频很好，喜欢你的内容",
    ]
    intent_result = extract_buyer_intent(sample_comments, top_n=5)
    print(f"高价值评论数: {intent_result['high_value_count']}")
    for c in intent_result["top_high_value_comments"][:3]:
        print(f"  - {c['comment']} (价值分: {c['value_score']})")

    # 3. 跨平台验证
    print("\n【测试3】跨平台需求验证")
    platforms_results = {
        "youtube": {"success": True, "demand_signals": {"strong_purchase_intent": {"weighted_score": 9}}},
        "tiktok": {"success": True, "demand_signals": {"strong_purchase_intent": {"weighted_score": 6}}},
        "xiaohongshu": {"success": True, "demand_signals": {"strong_purchase_intent": {"weighted_score": 3}}},
    }
    miner = SocialMediaMiner()
    cross = miner.cross_platform_validation("grip socks", platforms_results)
    print(f"一致性评分: {cross['consistency_score']}/100")
    print(f"建议: {cross['recommendation']}")