"""
工具脚本 (Utils)
================

通用工具和辅助函数：
- 数据格式转换
- 评分标准化
- 输出格式化
- 数据缓存
"""

import json
import re
from typing import Dict, List, Optional, Any
from datetime import datetime
from pathlib import Path


# ============================================================
# 数据缓存
# ============================================================

class DataCache:
    """简单的内存缓存"""

    def __init__(self, ttl_seconds: int = 3600):
        self.cache = {}
        self.ttl = ttl_seconds

    def get(self, key: str) -> Optional[Any]:
        if key in self.cache:
            value, timestamp = self.cache[key]
            if (datetime.now() - timestamp).total_seconds() < self.ttl:
                return value
            del self.cache[key]
        return None

    def set(self, key: str, value: Any) -> None:
        self.cache[key] = (value, datetime.now())

    def clear(self) -> None:
        self.cache = {}


# 全局缓存实例
_global_cache = DataCache()


def get_cache() -> DataCache:
    """获取全局缓存"""
    return _global_cache


# ============================================================
# 评分标准化
# ============================================================

def normalize_score(score: float, min_val: float = 0, max_val: float = 100) -> float:
    """标准化评分到0-100"""
    return max(0, min(100, ((score - min_val) / (max_val - min_val)) * 100))


def calculate_weighted_score(
    scores: Dict[str, float], weights: Dict[str, float]
) -> float:
    """计算加权分数"""
    total = 0
    weight_sum = 0
    for key, score in scores.items():
        weight = weights.get(key, 0)
        total += score * weight
        weight_sum += weight
    return total / weight_sum if weight_sum > 0 else 0


# ============================================================
# 数据清洗与转换
# ============================================================

def clean_text(text: str) -> str:
    """清洗文本：去除多余空格、特殊字符"""
    if not text:
        return ""
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"[^\w\s\u4e00-\u9fa5,.!?;:]", "", text)
    return text.strip()


def extract_keywords(text: str, top_n: int = 20) -> List[str]:
    """从文本中提取关键词"""
    if not text:
        return []

    # 简单分词（英文）
    words = re.findall(r"\b[a-zA-Z]{3,}\b", text.lower())

    # 中文按字符切分
    chinese_chars = re.findall(r"[\u4e00-\u9fa5]{2,}", text)

    # 合并
    all_words = words + chinese_chars

    # 去重
    seen = set()
    unique = []
    for w in all_words:
        if w not in seen:
            seen.add(w)
            unique.append(w)

    return unique[:top_n]


def merge_dicts(dict1: Dict, dict2: Dict) -> Dict:
    """深度合并字典"""
    result = dict1.copy()
    for key, value in dict2.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = merge_dicts(result[key], value)
        else:
            result[key] = value
    return result


# ============================================================
# 输出格式化
# ============================================================

def format_currency(amount: float, currency: str = "USD") -> str:
    """格式化货币"""
    symbols = {"USD": "$", "CNY": "¥", "EUR": "€", "GBP": "£"}
    symbol = symbols.get(currency, "$")
    return f"{symbol}{amount:.2f}"


def format_percentage(value: float, decimal: int = 2) -> str:
    """格式化百分比"""
    return f"{value:.{decimal}f}%"


def format_score(score: float) -> str:
    """格式化评分（带颜色标签）"""
    if score >= 80:
        return f"🟢 {score}/100 (S级)"
    elif score >= 65:
        return f"🟡 {score}/100 (A级)"
    elif score >= 50:
        return f"🟠 {score}/100 (B级)"
    elif score >= 35:
        return f"🔴 {score}/100 (C级)"
    else:
        return f"⚫ {score}/100 (D级)"


def print_section(title: str, level: int = 1) -> None:
    """打印分割标题"""
    if level == 1:
        print("\n" + "=" * 60)
        print(title)
        print("=" * 60)
    elif level == 2:
        print("\n" + "-" * 40)
        print(title)
        print("-" * 40)
    else:
        print(f"\n{title}")


# ============================================================
# 数据验证
# ============================================================

def validate_input(data: Dict, required_keys: List[str]) -> bool:
    """验证输入数据完整性"""
    if not isinstance(data, dict):
        return False
    return all(key in data and data[key] is not None for key in required_keys)


def safe_get(dicts: Dict, *keys, default=None):
    """安全获取嵌套字典的值"""
    current = dicts
    for key in keys:
        if isinstance(current, dict) and key in current:
            current = current[key]
        else:
            return default
    return current


# ============================================================
# JSON/文件操作
# ============================================================

def save_json(data: Any, filepath: str) -> bool:
    """保存JSON文件"""
    try:
        path = Path(filepath)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(f"保存JSON失败: {e}")
        return False


def load_json(filepath: str) -> Optional[Any]:
    """加载JSON文件"""
    try:
        path = Path(filepath)
        if not path.exists():
            return None
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"加载JSON失败: {e}")
        return None


# ============================================================
# 评分辅助
# ============================================================

def score_to_grade(score: float) -> str:
    """评分转等级"""
    if score >= 80:
        return "S"
    elif score >= 65:
        return "A"
    elif score >= 50:
        return "B"
    elif score >= 35:
        return "C"
    else:
        return "D"


def grade_to_color(grade: str) -> str:
    """等级转颜色标签"""
    colors = {"S": "🟢", "A": "🟡", "B": "🟠", "C": "🔴", "D": "⚫"}
    return colors.get(grade, "⚪")


# ============================================================
# 时间相关
# ============================================================

def timestamp() -> str:
    """获取当前时间戳字符串"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def iso_timestamp() -> str:
    """获取ISO格式时间戳"""
    return datetime.now().isoformat()


if __name__ == "__main__":
    print_section("Utils工具脚本测试")

    # 1. 评分格式化
    print("\n【测试1】评分格式化")
    for s in [95, 75, 55, 40, 20]:
        print(f"  评分{s}: {format_score(s)} ({score_to_grade(s)})")

    # 2. 数据清洗
    print("\n【测试2】数据清洗")
    dirty_text = "  Hello    World! 你好世界  test@123  "
    print(f"  原文: '{dirty_text}'")
    print(f"  清洗: '{clean_text(dirty_text)}'")

    # 3. 关键词提取
    print("\n【测试3】关键词提取")
    sample = "Pilates grip socks are essential for pilates class. 防滑袜是普拉提必备"
    print(f"  关键词: {extract_keywords(sample, top_n=10)}")

    # 4. 缓存测试
    print("\n【测试4】缓存测试")
    cache = get_cache()
    cache.set("test_key", {"data": "test_value"})
    print(f"  读取: {cache.get('test_key')}")