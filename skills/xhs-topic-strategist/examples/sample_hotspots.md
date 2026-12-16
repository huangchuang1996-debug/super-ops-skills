# Sample Hotspots

以下 15 条为示例热点数据，用于演示本 Skill 的输入结构。它们不是实际今日热榜，不代表真实平台排名。

```text
[
  {
    "keyword": "高温天气",
    "source": "示例数据",
    "source_type": "evergreen",
    "captured_at": "示例数据，非实际抓取",
    "verification_status": "非实时热点，基于常青需求生成",
    "summary": "夏季高温下用户关注防晒、出油、补水、轻食、通勤舒适和宠物护理。",
    "trend_type": "季节天气型",
    "sentiment": "neutral",
    "related_keywords": ["防晒", "补水", "出油", "通勤", "宠物高温"],
    "suitable_niches": ["护肤", "穿搭", "健康养生", "宠物"],
    "risk_level": "medium"
  },
  {
    "keyword": "换季护肤",
    "source": "用户提供示例",
    "source_type": "user_provided",
    "captured_at": "示例数据，非实际抓取",
    "verification_status": "用户提供，待核实",
    "summary": "换季时皮肤泛红、爆皮、干燥和敏感护理需求上升，适合做护理记录和避坑清单。",
    "trend_type": "季节天气型",
    "sentiment": "mixed",
    "related_keywords": ["敏感肌", "泛红", "爆皮", "精简护肤"],
    "suitable_niches": ["护肤", "健康养生"],
    "risk_level": "high"
  },
  {
    "keyword": "开学季",
    "source": "示例数据",
    "source_type": "evergreen",
    "captured_at": "示例数据，非实际抓取",
    "verification_status": "非实时热点，基于常青需求生成",
    "summary": "开学前后用户关注学习用品、作息恢复、校园穿搭、护肤和宿舍收纳。",
    "trend_type": "节日节点型",
    "sentiment": "neutral",
    "related_keywords": ["开学", "宿舍", "学习用品", "校园护肤"],
    "suitable_niches": ["K12 教育", "读书成长", "护肤", "家居家装"],
    "risk_level": "medium"
  },
  {
    "keyword": "AI 办公自动化",
    "source": "示例数据",
    "source_type": "evergreen",
    "captured_at": "示例数据，非实际抓取",
    "verification_status": "待核实",
    "summary": "职场用户关注 ChatGPT、Claude、Cursor 和自动化工作流在办公中的使用。",
    "trend_type": "技术工具型",
    "sentiment": "positive",
    "related_keywords": ["ChatGPT", "Claude", "Cursor", "自动化", "办公效率"],
    "suitable_niches": ["AI 工具效率", "职场"],
    "risk_level": "low"
  },
  {
    "keyword": "裁员与求职",
    "source": "用户提供示例",
    "source_type": "user_provided",
    "captured_at": "示例数据，非实际抓取",
    "verification_status": "用户提供，待核实",
    "summary": "职场用户关注简历优化、面试准备、职业风险和情绪稳定。",
    "trend_type": "社会事件型",
    "sentiment": "mixed",
    "related_keywords": ["裁员", "求职", "简历", "面试", "职业规划"],
    "suitable_niches": ["职场", "情绪心理"],
    "risk_level": "medium"
  },
  {
    "keyword": "宝宝入园",
    "source": "示例数据",
    "source_type": "evergreen",
    "captured_at": "示例数据，非实际抓取",
    "verification_status": "非实时热点，基于常青需求生成",
    "summary": "入园季家长关注分离焦虑、作息衔接、物品准备和亲子沟通。",
    "trend_type": "教育考试型",
    "sentiment": "mixed",
    "related_keywords": ["入园准备", "分离焦虑", "亲子沟通", "作息"],
    "suitable_niches": ["母婴育儿", "亲子教育"],
    "risk_level": "high"
  },
  {
    "keyword": "双11预热",
    "source": "用户提供示例",
    "source_type": "user_provided",
    "captured_at": "示例数据，非实际抓取",
    "verification_status": "用户提供，待核实",
    "summary": "购物节前用户关注囤货清单、预算、比价、避坑和品类决策。",
    "trend_type": "节日节点型",
    "sentiment": "neutral",
    "related_keywords": ["购物节", "囤货", "护肤清单", "预算", "避坑"],
    "suitable_niches": ["护肤", "食品饮料", "数码家电", "财商理财"],
    "risk_level": "medium"
  },
  {
    "keyword": "周末本地游",
    "source": "示例数据",
    "source_type": "evergreen",
    "captured_at": "示例数据，非实际抓取",
    "verification_status": "非实时热点，基于常青需求生成",
    "summary": "同城用户关注周末路线、室内活动、亲子友好和低成本出行。",
    "trend_type": "节日节点型",
    "sentiment": "positive",
    "related_keywords": ["周末去哪", "同城", "路线", "亲子友好"],
    "suitable_niches": ["本地生活", "旅行", "摄影拍照"],
    "risk_level": "low"
  },
  {
    "keyword": "新手机发布",
    "source": "示例数据",
    "source_type": "evergreen",
    "captured_at": "示例数据，非实际抓取",
    "verification_status": "待核实",
    "summary": "新品发布节点用户关注参数、拍照、续航、价格和是否值得换机。",
    "trend_type": "消费新品型",
    "sentiment": "neutral",
    "related_keywords": ["手机", "参数", "拍照", "换机", "新品"],
    "suitable_niches": ["数码家电", "摄影拍照"],
    "risk_level": "medium"
  },
  {
    "keyword": "减脂餐",
    "source": "示例数据",
    "source_type": "evergreen",
    "captured_at": "示例数据，非实际抓取",
    "verification_status": "非实时热点，基于常青需求生成",
    "summary": "用户持续关注减脂期饮食、便当、轻食和好吃的低负担搭配。",
    "trend_type": "健康安全型",
    "sentiment": "mixed",
    "related_keywords": ["轻食", "便当", "热量", "健身", "饮食"],
    "suitable_niches": ["美食烘焙", "运动健身", "健康养生"],
    "risk_level": "high"
  },
  {
    "keyword": "通勤穿搭",
    "source": "示例数据",
    "source_type": "evergreen",
    "captured_at": "示例数据，非实际抓取",
    "verification_status": "非实时热点，基于常青需求生成",
    "summary": "职场用户关注舒适、得体、不闷热、不无聊的通勤穿搭。",
    "trend_type": "季节天气型",
    "sentiment": "positive",
    "related_keywords": ["上班穿搭", "通勤", "夏季", "得体"],
    "suitable_niches": ["穿搭", "职场"],
    "risk_level": "low"
  },
  {
    "keyword": "情绪内耗",
    "source": "示例数据",
    "source_type": "evergreen",
    "captured_at": "示例数据，非实际抓取",
    "verification_status": "待核实",
    "summary": "用户关注焦虑、关系边界、职场压力和低能量自我照顾。",
    "trend_type": "情绪共鸣型",
    "sentiment": "mixed",
    "related_keywords": ["焦虑", "低能量", "边界感", "压力"],
    "suitable_niches": ["情绪心理", "职场", "读书成长"],
    "risk_level": "high"
  },
  {
    "keyword": "宠物高温护理",
    "source": "示例数据",
    "source_type": "evergreen",
    "captured_at": "示例数据，非实际抓取",
    "verification_status": "非实时热点，基于常青需求生成",
    "summary": "高温天气下宠物主人关注遛狗时间、饮水、防暑和室内降温。",
    "trend_type": "健康安全型",
    "sentiment": "neutral",
    "related_keywords": ["宠物", "高温", "遛狗", "防暑", "饮水"],
    "suitable_niches": ["宠物"],
    "risk_level": "medium"
  },
  {
    "keyword": "租房改造",
    "source": "示例数据",
    "source_type": "evergreen",
    "captured_at": "示例数据，非实际抓取",
    "verification_status": "非实时热点，基于常青需求生成",
    "summary": "租房用户关注低成本、可复原、不动硬装的空间改善方法。",
    "trend_type": "情绪共鸣型",
    "sentiment": "positive",
    "related_keywords": ["租房", "改造", "收纳", "低成本", "可复原"],
    "suitable_niches": ["家居家装", "本地生活"],
    "risk_level": "low"
  },
  {
    "keyword": "考试季",
    "source": "示例数据",
    "source_type": "evergreen",
    "captured_at": "示例数据，非实际抓取",
    "verification_status": "非实时热点，基于常青需求生成",
    "summary": "学生和家长关注复习计划、错题整理、情绪稳定和考试准备。",
    "trend_type": "教育考试型",
    "sentiment": "mixed",
    "related_keywords": ["复习", "错题", "考试", "学习效率"],
    "suitable_niches": ["K12 教育", "读书成长", "情绪心理"],
    "risk_level": "high"
  }
]
```

