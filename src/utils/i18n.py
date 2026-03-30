"""
i18n — Korean / English / Japanese
Usage:
    from src.utils.i18n import t, set_lang, LANGUAGES
    set_lang("ko")
    t("sidebar.title")  # → "🃏 TCG Keyword"
"""

from typing import Literal

Lang = Literal["ko", "en", "ja"]

LANGUAGES: dict[str, str] = {
    "ko": "🇰🇷 한국어",
    "en": "🇺🇸 English",
    "ja": "🇯🇵 日本語",
}

_TRANSLATIONS: dict[str, dict[Lang, str]] = {
    # ── Sidebar ──────────────────────────────────────────────────────────────
    "sidebar.title": {
        "ko": "🃏 TCG Keyword",
        "en": "🃏 TCG Keyword",
        "ja": "🃏 TCG Keyword",
    },
    "sidebar.caption": {
        "ko": "갭라자 트렌드 분석 대시보드",
        "en": "Gap trader trend analysis dashboard",
        "ja": "価格差トレーダー向けトレンド分析ダッシュボード",
    },
    "sidebar.menu.trend": {
        "ko": "📈 트렌드 키워드",
        "en": "📈 Trend Keywords",
        "ja": "📈 トレンドキーワード",
    },
    "sidebar.menu.gap": {
        "ko": "💰 가격 갭 분석",
        "en": "💰 Price Gap Analysis",
        "ja": "💰 価格差分析",
    },
    "sidebar.menu.search": {
        "ko": "🔍 카드 검색",
        "en": "🔍 Card Search",
        "ja": "🔍 カード検索",
    },
    "sidebar.filter.title": {
        "ko": "타이틀 필터",
        "en": "Title Filter",
        "ja": "タイトルフィルター",
    },
    "sidebar.last_updated": {
        "ko": "🕐 마지막 업데이트",
        "en": "🕐 Last updated",
        "ja": "🕐 最終更新",
    },
    "sidebar.sample_warning": {
        "ko": "⚠️ 샘플 데이터 (스크래퍼 미연결)",
        "en": "⚠️ Sample data (scraper not connected)",
        "ja": "⚠️ サンプルデータ（スクレイパー未接続）",
    },
    # ── Risk levels ──────────────────────────────────────────────────────────
    "risk.low": {
        "ko": "낮음",
        "en": "Low",
        "ja": "低",
    },
    "risk.medium": {
        "ko": "중간",
        "en": "Medium",
        "ja": "中",
    },
    "risk.high": {
        "ko": "높음",
        "en": "High",
        "ja": "高",
    },
    # ── Page 1 — Trend Keywords ───────────────────────────────────────────────
    "trend.header": {
        "ko": "📈 트렌드 키워드",
        "en": "📈 Trend Keywords",
        "ja": "📈 トレンドキーワード",
    },
    "trend.kpi.tracked": {
        "ko": "추적 카드 수",
        "en": "Cards tracked",
        "ja": "追跡カード数",
    },
    "trend.kpi.tracked.unit": {
        "ko": "장",
        "en": "",
        "ja": "枚",
    },
    "trend.kpi.opportunity": {
        "ko": "기회 카드",
        "en": "Opportunity cards",
        "ja": "機会カード",
    },
    "trend.kpi.opportunity.delta": {
        "ko": "+3 vs 어제",
        "en": "+3 vs yesterday",
        "ja": "+3 昨日比",
    },
    "trend.kpi.avg_gap": {
        "ko": "평균 갭",
        "en": "Avg. gap",
        "ja": "平均ギャップ",
    },
    "trend.kpi.avg_gap.delta": {
        "ko": "+2.1%",
        "en": "+2.1%",
        "ja": "+2.1%",
    },
    "trend.kpi.top_title": {
        "ko": "1위 타이틀",
        "en": "Top title",
        "ja": "1位タイトル",
    },
    "trend.chart.top10": {
        "ko": "🔥 실시간 인기 키워드 TOP 10",
        "en": "🔥 Real-time Top 10 Keywords",
        "ja": "🔥 リアルタイム人気キーワード TOP 10",
    },
    "trend.chart.volume_label": {
        "ko": "거래량",
        "en": "Volume",
        "ja": "取引量",
    },
    "trend.chart.by_title": {
        "ko": "📊 타이틀별 거래량",
        "en": "📊 Volume by Title",
        "ja": "📊 タイトル別取引量",
    },
    "trend.chart.bar": {
        "ko": "📉 키워드 거래량 바 차트",
        "en": "📉 Keyword Volume Bar Chart",
        "ja": "📉 キーワード取引量バーチャート",
    },
    # ── Page 2 — Price Gap ────────────────────────────────────────────────────
    "gap.header": {
        "ko": "💰 JP → KR 가격 갭 분석",
        "en": "💰 JP → KR Price Gap Analysis",
        "ja": "💰 JP → KR 価格差分析",
    },
    "gap.caption": {
        "ko": "갭 15% 이상 & ROI 양수 카드만 매입 검토 대상",
        "en": "Only cards with gap ≥ 15% and positive ROI are purchase candidates",
        "ja": "価格差15%以上 & ROIプラスのカードのみ購入検討対象",
    },
    "gap.slider.min_roi": {
        "ko": "최소 ROI (%)",
        "en": "Min ROI (%)",
        "ja": "最低ROI (%)",
    },
    "gap.kpi.opportunity": {
        "ko": "기회 카드",
        "en": "Opportunity cards",
        "ja": "機会カード",
    },
    "gap.kpi.avg_roi": {
        "ko": "평균 ROI",
        "en": "Avg. ROI",
        "ja": "平均ROI",
    },
    "gap.kpi.top_gap": {
        "ko": "최대 갭",
        "en": "Highest gap",
        "ja": "最高差",
    },
    "gap.table.header": {
        "ko": "📋 기회 카드 목록",
        "en": "📋 Opportunity Card List",
        "ja": "📋 機会カードリスト",
    },
    "gap.col.card": {
        "ko": "카드명",
        "en": "Card",
        "ja": "カード名",
    },
    "gap.col.title": {
        "ko": "타이틀",
        "en": "Title",
        "ja": "タイトル",
    },
    "gap.col.jp_price": {
        "ko": "JP가격(¥)",
        "en": "JP Price(¥)",
        "ja": "JP価格(¥)",
    },
    "gap.col.kr_price": {
        "ko": "KR가격(₩)",
        "en": "KR Price(₩)",
        "ja": "KR価格(₩)",
    },
    "gap.col.gap": {
        "ko": "갭(%)",
        "en": "Gap(%)",
        "ja": "差(%)",
    },
    "gap.col.roi": {
        "ko": "ROI(%)",
        "en": "ROI(%)",
        "ja": "ROI(%)",
    },
    "gap.col.volume": {
        "ko": "JP거래량",
        "en": "JP Volume",
        "ja": "JP取引量",
    },
    "gap.col.risk": {
        "ko": "리스크",
        "en": "Risk",
        "ja": "リスク",
    },
    "gap.col.profit": {
        "ko": "예상수익(₩)",
        "en": "Est. Profit(₩)",
        "ja": "予想利益(₩)",
    },
    "gap.scatter.title": {
        "ko": "📊 ROI vs 갭 산점도",
        "en": "📊 ROI vs Gap Scatter",
        "ja": "📊 ROI vs 価格差 散布図",
    },
    "gap.scatter.x": {
        "ko": "가격 갭 (%)",
        "en": "Price Gap (%)",
        "ja": "価格差 (%)",
    },
    "gap.scatter.vline": {
        "ko": "갭 15% 기준선",
        "en": "15% gap threshold",
        "ja": "価格差15%基準線",
    },
    "gap.simulator.title": {
        "ko": "💡 월 수익 시뮬레이터",
        "en": "💡 Monthly Profit Simulator",
        "ja": "💡 月次利益シミュレーター",
    },
    "gap.simulator.slider": {
        "ko": "월 거래량 (장)",
        "en": "Monthly volume (cards)",
        "ja": "月間取引量 (枚)",
    },
    "gap.simulator.avg_profit": {
        "ko": "평균 카드당 수익",
        "en": "Avg. profit per card",
        "ja": "カード1枚あたりの平均利益",
    },
    "gap.simulator.monthly": {
        "ko": "예상 월 수익",
        "en": "Est. monthly profit",
        "ja": "予想月間利益",
    },
    "gap.simulator.monthly.delta": {
        "ko": "{n}장 기준",
        "en": "Based on {n} cards",
        "ja": "{n}枚基準",
    },
    "gap.simulator.capital": {
        "ko": "필요 초기 자본 (추정)",
        "en": "Est. initial capital",
        "ja": "必要初期資本 (推定)",
    },
    "gap.simulator.info": {
        "ko": "배송비 ₩5,000/장, 플랫폼 수수료 4% 반영된 수치입니다.",
        "en": "Includes ₩5,000/card shipping and 4% platform fee.",
        "ja": "配送料₩5,000/枚、プラットフォーム手数料4%込みの数値です。",
    },
    # ── Page 3 — Card Search ──────────────────────────────────────────────────
    "search.header": {
        "ko": "🔍 카드 검색",
        "en": "🔍 Card Search",
        "ja": "🔍 カード検索",
    },
    "search.selectbox": {
        "ko": "카드 선택",
        "en": "Select a card",
        "ja": "カードを選択",
    },
    "search.metric.jp_price": {
        "ko": "JP 가격",
        "en": "JP Price",
        "ja": "JP価格",
    },
    "search.metric.kr_price": {
        "ko": "KR 가격",
        "en": "KR Price",
        "ja": "KR価格",
    },
    "search.metric.gap": {
        "ko": "갭",
        "en": "Gap",
        "ja": "差",
    },
    "search.chart.history": {
        "ko": "📈 30일 가격 추이 (JP)",
        "en": "📈 30-Day Price History (JP)",
        "ja": "📈 30日間価格推移 (JP)",
    },
    "search.chart.y_axis": {
        "ko": "가격 (¥)",
        "en": "Price (¥)",
        "ja": "価格 (¥)",
    },
    "search.chart.current": {
        "ko": "현재가",
        "en": "Current",
        "ja": "現在価格",
    },
    "search.chart.market_price": {
        "ko": "JP 시장가",
        "en": "JP Market Price",
        "ja": "JP市場価格",
    },
    "search.info.card_name": {
        "ko": "**카드명**",
        "en": "**Card**",
        "ja": "**カード名**",
    },
    "search.info.title": {
        "ko": "**타이틀**",
        "en": "**Title**",
        "ja": "**タイトル**",
    },
    "search.info.volume": {
        "ko": "**JP 거래량**",
        "en": "**JP Volume**",
        "ja": "**JP取引量**",
    },
    "search.info.volume.unit": {
        "ko": "건 / 30일",
        "en": "txns / 30d",
        "ja": "件 / 30日",
    },
    "search.info.risk": {
        "ko": "**리스크**",
        "en": "**Risk**",
        "ja": "**リスク**",
    },
    "search.info.profit": {
        "ko": "**예상 수익 (1장)**",
        "en": "**Est. profit (1 card)**",
        "ja": "**予想利益 (1枚)**",
    },
    "search.card_info": {
        "ko": "📋 카드 정보",
        "en": "📋 Card Info",
        "ja": "📋 カード情報",
    },
    "search.verdict.buy": {
        "ko": "✅ 매입 검토 대상 (ROI ≥ 15%)",
        "en": "✅ Purchase candidate (ROI ≥ 15%)",
        "ja": "✅ 購入検討対象 (ROI ≥ 15%)",
    },
    "search.verdict.watch": {
        "ko": "⚠️ 갭 부족 — 관망 추천",
        "en": "⚠️ Insufficient gap — watch only",
        "ja": "⚠️ 差不足 — 様子見推奨",
    },
    "search.verdict.skip": {
        "ko": "❌ 수익 불가 구간",
        "en": "❌ Unprofitable",
        "ja": "❌ 利益不可区間",
    },
}

# ── Runtime state ─────────────────────────────────────────────────────────────
_current_lang: Lang = "ko"


def set_lang(lang: Lang) -> None:
    global _current_lang
    _current_lang = lang


def get_lang() -> Lang:
    return _current_lang


def t(key: str, **kwargs) -> str:
    """Return translated string for the current language.
    Supports simple format substitution: t("key", n=100) → "100장 기준"
    Falls back to English, then the key itself if missing.
    """
    entry = _TRANSLATIONS.get(key)
    if entry is None:
        return key
    text = entry.get(_current_lang) or entry.get("en") or key
    if kwargs:
        text = text.format(**kwargs)
    return text


def risk_label(risk_key: str) -> str:
    """Convert internal risk key ('low'|'medium'|'high') to localized label."""
    return t(f"risk.{risk_key}")
