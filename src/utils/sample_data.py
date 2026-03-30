"""
Sample data for UI development.
Replace with real scraper output once src/scrapers/ is implemented.
"""

import pandas as pd
from datetime import datetime, timedelta
import random

random.seed(42)


def get_trending_keywords() -> pd.DataFrame:
    """Top trending card keywords (JP market)."""
    data = [
        {"rank": 1, "keyword": "ナンジャモ SAR", "title": "ポケモンカード", "volume": 4821, "trend": "+18%", "direction": "up"},
        {"rank": 2, "keyword": "ボーマンダex SAR", "title": "ポケモンカード", "volume": 3902, "trend": "+31%", "direction": "up"},
        {"rank": 3, "keyword": "イーブイヒーローズ BOX", "title": "ポケモンカード", "volume": 3541, "trend": "+5%", "direction": "up"},
        {"rank": 4, "keyword": "ブラッキーVMAX SA", "title": "ポケモンカード", "volume": 2988, "trend": "-3%", "direction": "down"},
        {"rank": 5, "keyword": "レックウザVMAX SA", "title": "ポケモンカード", "volume": 2741, "trend": "+12%", "direction": "up"},
        {"rank": 6, "keyword": "ルフィ SP", "title": "ワンピースカード", "volume": 2310, "trend": "+44%", "direction": "up"},
        {"rank": 7, "keyword": "ブラックノア SP", "title": "ワンピースカード", "volume": 1980, "trend": "+22%", "direction": "up"},
        {"rank": 8, "keyword": "ブルーアイズ レリーフ", "title": "遊戯王", "volume": 1754, "trend": "-8%", "direction": "down"},
        {"rank": 9, "keyword": "イオナ SAR", "title": "ポケモンカード", "volume": 1632, "trend": "+7%", "direction": "up"},
        {"rank": 10, "keyword": "ピカチュウ プロモ 限定", "title": "ポケモンカード", "volume": 1421, "trend": "+55%", "direction": "up"},
    ]
    return pd.DataFrame(data)


def get_price_gap_data() -> pd.DataFrame:
    """JP vs KR price gap analysis."""
    data = [
        {"card": "ナンジャモ SAR", "title": "ポケモンカード", "jp_price": 85000, "kr_price": 120000, "gap_pct": 41.2, "volume_jp": 312, "risk": "medium"},
        {"card": "ボーマンダex SAR", "title": "ポケモンカード", "jp_price": 42000, "kr_price": 65000, "gap_pct": 54.8, "volume_jp": 287, "risk": "low"},
        {"card": "ブラッキーVMAX SA", "title": "ポケモンカード", "jp_price": 280000, "kr_price": 380000, "gap_pct": 35.7, "volume_jp": 44, "risk": "high"},
        {"card": "レックウザVMAX SA", "title": "ポケモンカード", "jp_price": 300000, "kr_price": 390000, "gap_pct": 30.0, "volume_jp": 38, "risk": "high"},
        {"card": "ルフィ SP", "title": "ワンピースカード", "jp_price": 28000, "kr_price": 48000, "gap_pct": 71.4, "volume_jp": 521, "risk": "low"},
        {"card": "ブラックノア SP", "title": "ワンピースカード", "jp_price": 15000, "kr_price": 24000, "gap_pct": 60.0, "volume_jp": 438, "risk": "low"},
        {"card": "イオナ SAR", "title": "ポケモンカード", "jp_price": 52000, "kr_price": 72000, "gap_pct": 38.5, "volume_jp": 198, "risk": "medium"},
        {"card": "イーブイヒーローズ BOX", "title": "ポケモンカード", "jp_price": 70000, "kr_price": 95000, "gap_pct": 35.7, "volume_jp": 156, "risk": "medium"},
        {"card": "ピカチュウ プロモ", "title": "ポケモンカード", "jp_price": 12000, "kr_price": 22000, "gap_pct": 83.3, "volume_jp": 89, "risk": "low"},
        {"card": "ブルーアイズ レリーフ", "title": "遊戯王", "jp_price": 35000, "kr_price": 42000, "gap_pct": 20.0, "volume_jp": 312, "risk": "low"},
    ]
    df = pd.DataFrame(data)
    df["profit_per_card"] = ((df["kr_price"] - df["jp_price"]) * 0.96 - 5000).astype(int)
    df["roi_pct"] = ((df["profit_per_card"] / df["jp_price"]) * 100).round(1)
    return df


def get_price_history(card_name: str) -> pd.DataFrame:
    """30-day price history for a card."""
    base_prices = {
        "ナンジャモ SAR": 85000,
        "ボーマンダex SAR": 42000,
        "ルフィ SP": 28000,
        "ブラックノア SP": 15000,
        "イオナ SAR": 52000,
    }
    base = base_prices.get(card_name, 50000)
    dates = [datetime.today() - timedelta(days=i) for i in range(29, -1, -1)]
    prices = []
    p = base * 0.8
    for _ in dates:
        p += random.randint(-2000, 3000)
        p = max(p, base * 0.5)
        prices.append(int(p))
    return pd.DataFrame({"date": dates, "jp_price": prices})


def get_market_summary() -> dict:
    return {
        "total_cards_tracked": 200,
        "opportunity_cards": 23,
        "avg_gap_pct": 42.1,
        "top_title": "ポケモンカード",
        "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
