import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from src.utils.sample_data import (
    get_trending_keywords,
    get_price_gap_data,
    get_price_history,
    get_market_summary,
)

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="TCG Keyword Analysis",
    page_icon="🃏",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.title("🃏 TCG Keyword")
    st.caption("갭라자 트렌드 분석 대시보드")
    st.divider()

    page = st.radio(
        "메뉴",
        ["📈 트렌드 키워드", "💰 가격 갭 분석", "🔍 카드 검색"],
        label_visibility="collapsed",
    )

    st.divider()

    title_filter = st.multiselect(
        "타이틀 필터",
        ["ポケモンカード", "ワンピースカード", "遊戯王"],
        default=["ポケモンカード", "ワンピースカード", "遊戯王"],
    )

    st.divider()
    summary = get_market_summary()
    st.caption(f"🕐 마지막 업데이트\n{summary['last_updated']}")
    st.caption("⚠️ 샘플 데이터 (스크래퍼 미연결)")


# ── Helper ────────────────────────────────────────────────────────────────────
def risk_badge(risk: str) -> str:
    colors = {"낮음": "🟢", "중간": "🟡", "높음": "🔴"}
    return f"{colors.get(risk, '⚪')} {risk}"


def fmt_jpy(val: int) -> str:
    return f"¥{val:,.0f}"


def fmt_krw(val: int) -> str:
    return f"₩{val:,.0f}"


# ══════════════════════════════════════════════════════════════════════════════
# PAGE 1 — 트렌드 키워드
# ══════════════════════════════════════════════════════════════════════════════
if page == "📈 트렌드 키워드":
    st.header("📈 트렌드 키워드", divider="gray")

    # KPI row
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("추적 카드 수", f"{summary['total_cards_tracked']}장")
    col2.metric("기회 카드", f"{summary['opportunity_cards']}장", "+3 vs 어제")
    col3.metric("평균 갭", f"{summary['avg_gap_pct']}%", "+2.1%")
    col4.metric("1위 타이틀", summary["top_title"])

    st.divider()

    df = get_trending_keywords()
    df_filtered = df[df["title"].isin(title_filter)]

    col_left, col_right = st.columns([1, 1])

    with col_left:
        st.subheader("🔥 실시간 인기 키워드 TOP 10")
        for _, row in df_filtered.iterrows():
            arrow = "↑" if row["direction"] == "up" else "↓"
            color = "normal" if row["direction"] == "up" else "inverse"
            with st.container(border=True):
                c1, c2, c3 = st.columns([1, 5, 2])
                c1.markdown(f"### {row['rank']}")
                c2.markdown(f"**{row['keyword']}**  \n`{row['title']}`")
                c3.metric("거래량", f"{row['volume']:,}", row["trend"], delta_color=color)

    with col_right:
        st.subheader("📊 타이틀별 거래량")
        title_vol = df_filtered.groupby("title")["volume"].sum().reset_index()
        fig = px.pie(
            title_vol,
            names="title",
            values="volume",
            color_discrete_sequence=["#FF4B4B", "#0068C9", "#FFD700"],
            hole=0.4,
        )
        fig.update_layout(margin=dict(t=20, b=20, l=20, r=20), height=320)
        st.plotly_chart(fig, use_container_width=True)

        st.subheader("📉 키워드 거래량 바 차트")
        fig2 = px.bar(
            df_filtered.sort_values("volume", ascending=True),
            x="volume",
            y="keyword",
            orientation="h",
            color="title",
            color_discrete_sequence=["#FF4B4B", "#0068C9", "#FFD700"],
        )
        fig2.update_layout(
            margin=dict(t=10, b=10, l=10, r=10),
            height=320,
            showlegend=False,
            yaxis_title="",
            xaxis_title="거래량",
        )
        st.plotly_chart(fig2, use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE 2 — 가격 갭 분석
# ══════════════════════════════════════════════════════════════════════════════
elif page == "💰 가격 갭 분석":
    st.header("💰 JP → KR 가격 갭 분석", divider="gray")
    st.caption("갭 15% 이상 & ROI 양수 카드만 매입 검토 대상")

    df = get_price_gap_data()
    df_filtered = df[df["title"].isin(title_filter)].copy()

    # ROI 필터
    min_roi = st.slider("최소 ROI (%)", min_value=0, max_value=80, value=15, step=5)
    df_opps = df_filtered[df_filtered["roi_pct"] >= min_roi].sort_values("roi_pct", ascending=False)

    # KPI
    col1, col2, col3 = st.columns(3)
    col1.metric("기회 카드", f"{len(df_opps)}장")
    col2.metric("평균 ROI", f"{df_opps['roi_pct'].mean():.1f}%" if len(df_opps) else "—")
    col3.metric("최고 갭", f"{df_opps['gap_pct'].max():.1f}%" if len(df_opps) else "—")

    st.divider()
    st.subheader("📋 기회 카드 목록")

    display_df = df_opps[["card", "title", "jp_price", "kr_price", "gap_pct", "roi_pct", "volume_jp", "risk", "profit_per_card"]].copy()
    display_df.columns = ["카드명", "타이틀", "JP가격(¥)", "KR가격(₩)", "갭(%)", "ROI(%)", "JP거래량", "리스크", "예상수익(₩)"]

    st.dataframe(
        display_df,
        use_container_width=True,
        column_config={
            "JP가격(¥)": st.column_config.NumberColumn(format="¥%d"),
            "KR가격(₩)": st.column_config.NumberColumn(format="₩%d"),
            "갭(%)": st.column_config.NumberColumn(format="%.1f%%"),
            "ROI(%)": st.column_config.NumberColumn(format="%.1f%%"),
            "예상수익(₩)": st.column_config.NumberColumn(format="₩%d"),
        },
        hide_index=True,
    )

    st.divider()

    col_l, col_r = st.columns(2)

    with col_l:
        st.subheader("📊 ROI vs 갭 산점도")
        fig = px.scatter(
            df_filtered,
            x="gap_pct",
            y="roi_pct",
            size="volume_jp",
            color="risk",
            hover_name="card",
            color_discrete_map={"낮음": "#00CC88", "중간": "#FFD700", "높음": "#FF4B4B"},
            labels={"gap_pct": "가격 갭 (%)", "roi_pct": "ROI (%)"},
        )
        fig.add_vline(x=15, line_dash="dash", line_color="gray", annotation_text="갭 15% 기준선")
        fig.add_hline(y=0, line_dash="dash", line_color="gray", annotation_text="ROI 0%")
        fig.update_layout(height=350, margin=dict(t=20, b=20))
        st.plotly_chart(fig, use_container_width=True)

    with col_r:
        st.subheader("💡 월 수익 시뮬레이터")
        monthly_cards = st.slider("월 거래량 (장)", 10, 500, 100, step=10)
        avg_profit = df_opps["profit_per_card"].mean() if len(df_opps) else 0
        monthly_profit = int(avg_profit * monthly_cards)

        st.metric("평균 카드당 수익", fmt_krw(int(avg_profit)))
        st.metric("예상 월 수익", fmt_krw(monthly_profit), f"{monthly_cards}장 기준")

        capital = df_opps["jp_price"].mean() * monthly_cards if len(df_opps) else 0
        st.metric("필요 초기 자본 (추정)", f"¥{int(capital / monthly_cards * monthly_cards):,}")

        st.info("배송비 ₩5,000/장, 플랫폼 수수료 4% 반영된 수치입니다.")


# ══════════════════════════════════════════════════════════════════════════════
# PAGE 3 — 카드 검색
# ══════════════════════════════════════════════════════════════════════════════
elif page == "🔍 카드 검색":
    st.header("🔍 카드 검색", divider="gray")

    gap_df = get_price_gap_data()
    card_list = gap_df["card"].tolist()

    selected = st.selectbox("카드 선택 (또는 직접 입력)", card_list)

    if selected:
        row = gap_df[gap_df["card"] == selected].iloc[0]

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("JP 가격", fmt_jpy(row["jp_price"]))
        col2.metric("KR 가격", fmt_krw(row["kr_price"]))
        col3.metric("갭", f"{row['gap_pct']:.1f}%")
        col4.metric("ROI", f"{row['roi_pct']:.1f}%", delta_color="normal" if row["roi_pct"] > 0 else "inverse")

        st.divider()

        col_l, col_r = st.columns([2, 1])

        with col_l:
            st.subheader("📈 30일 가격 추이 (JP)")
            hist = get_price_history(selected)
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=hist["date"],
                y=hist["jp_price"],
                mode="lines+markers",
                line=dict(color="#FF4B4B", width=2),
                marker=dict(size=4),
                name="JP 시장가",
            ))
            fig.add_hline(
                y=row["jp_price"],
                line_dash="dot",
                line_color="#aaa",
                annotation_text="현재가",
            )
            fig.update_layout(
                yaxis_title="가격 (¥)",
                xaxis_title="",
                height=320,
                margin=dict(t=10, b=10),
            )
            st.plotly_chart(fig, use_container_width=True)

        with col_r:
            st.subheader("📋 카드 정보")
            with st.container(border=True):
                st.markdown(f"**카드명**  \n{row['card']}")
                st.markdown(f"**타이틀**  \n{row['title']}")
                st.markdown(f"**JP 거래량**  \n{row['volume_jp']:,}건 / 30일")
                st.markdown(f"**리스크**  \n{risk_badge(row['risk'])}")
                st.markdown(f"**예상 수익 (1장)**  \n{fmt_krw(row['profit_per_card'])}")

            if row["roi_pct"] >= 15:
                st.success("✅ 매입 검토 대상 (ROI ≥ 15%)")
            elif row["roi_pct"] >= 0:
                st.warning("⚠️ 갭 부족 — 관망 추천")
            else:
                st.error("❌ 수익 불가 구간")
