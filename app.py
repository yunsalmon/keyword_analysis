import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from src.utils.sample_data import (
    get_trending_keywords,
    get_price_gap_data,
    get_price_history,
    get_market_summary,
)
from src.utils.i18n import t, set_lang, get_lang, risk_label, LANGUAGES

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="TCG Keyword Analysis",
    page_icon="🃏",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Language bootstrap ────────────────────────────────────────────────────────
# Persist lang selection across reruns via session_state
if "lang" not in st.session_state:
    st.session_state["lang"] = "ko"

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    # Language selector — top of sidebar
    lang_choice = st.selectbox(
        "🌐",
        options=list(LANGUAGES.keys()),
        format_func=lambda k: LANGUAGES[k],
        index=list(LANGUAGES.keys()).index(st.session_state["lang"]),
        label_visibility="collapsed",
    )
    if lang_choice != st.session_state["lang"]:
        st.session_state["lang"] = lang_choice
        st.rerun()

    set_lang(st.session_state["lang"])

    st.title(t("sidebar.title"))
    st.caption(t("sidebar.caption"))
    st.divider()

    menu_items = [
        t("sidebar.menu.trend"),
        t("sidebar.menu.gap"),
        t("sidebar.menu.search"),
    ]
    page = st.radio("menu", menu_items, label_visibility="collapsed")

    st.divider()

    title_filter = st.multiselect(
        t("sidebar.filter.title"),
        ["ポケモンカード", "ワンピースカード", "遊戯王"],
        default=["ポケモンカード", "ワンピースカード", "遊戯王"],
    )

    st.divider()
    summary = get_market_summary()
    st.caption(f"{t('sidebar.last_updated')}\n{summary['last_updated']}")
    st.caption(t("sidebar.sample_warning"))


# ── Helpers ───────────────────────────────────────────────────────────────────
RISK_ICONS = {"low": "🟢", "medium": "🟡", "high": "🔴"}

def risk_badge(risk_key: str) -> str:
    icon = RISK_ICONS.get(risk_key, "⚪")
    return f"{icon} {risk_label(risk_key)}"

def fmt_jpy(val: int) -> str:
    return f"¥{val:,.0f}"

def fmt_krw(val: int) -> str:
    return f"₩{val:,.0f}"


# ══════════════════════════════════════════════════════════════════════════════
# PAGE 1 — Trend Keywords
# ══════════════════════════════════════════════════════════════════════════════
if page == t("sidebar.menu.trend"):
    st.header(t("trend.header"), divider="gray")

    col1, col2, col3, col4 = st.columns(4)
    unit = t("trend.kpi.tracked.unit")
    col1.metric(t("trend.kpi.tracked"), f"{summary['total_cards_tracked']}{unit}")
    col2.metric(t("trend.kpi.opportunity"), f"{summary['opportunity_cards']}{unit}", t("trend.kpi.opportunity.delta"))
    col3.metric(t("trend.kpi.avg_gap"), f"{summary['avg_gap_pct']}%", t("trend.kpi.avg_gap.delta"))
    col4.metric(t("trend.kpi.top_title"), summary["top_title"])

    st.divider()

    df = get_trending_keywords()
    df_filtered = df[df["title"].isin(title_filter)]

    col_left, col_right = st.columns([1, 1])

    with col_left:
        st.subheader(t("trend.chart.top10"))
        for _, row in df_filtered.iterrows():
            color = "normal" if row["direction"] == "up" else "inverse"
            with st.container(border=True):
                c1, c2, c3 = st.columns([1, 5, 2])
                c1.markdown(f"### {row['rank']}")
                c2.markdown(f"**{row['keyword']}**  \n`{row['title']}`")
                c3.metric(t("trend.chart.volume_label"), f"{row['volume']:,}", row["trend"], delta_color=color)

    with col_right:
        st.subheader(t("trend.chart.by_title"))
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

        st.subheader(t("trend.chart.bar"))
        fig2 = px.bar(
            df_filtered.sort_values("volume", ascending=True),
            x="volume",
            y="keyword",
            orientation="h",
            color="title",
            color_discrete_sequence=["#FF4B4B", "#0068C9", "#FFD700"],
            labels={"volume": t("trend.chart.volume_label")},
        )
        fig2.update_layout(
            margin=dict(t=10, b=10, l=10, r=10),
            height=320,
            showlegend=False,
            yaxis_title="",
        )
        st.plotly_chart(fig2, use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE 2 — Price Gap Analysis
# ══════════════════════════════════════════════════════════════════════════════
elif page == t("sidebar.menu.gap"):
    st.header(t("gap.header"), divider="gray")
    st.caption(t("gap.caption"))

    df = get_price_gap_data()
    df_filtered = df[df["title"].isin(title_filter)].copy()

    min_roi = st.slider(t("gap.slider.min_roi"), min_value=0, max_value=80, value=15, step=5)
    df_opps = df_filtered[df_filtered["roi_pct"] >= min_roi].sort_values("roi_pct", ascending=False)

    col1, col2, col3 = st.columns(3)
    unit = t("trend.kpi.tracked.unit")
    col1.metric(t("gap.kpi.opportunity"), f"{len(df_opps)}{unit}")
    col2.metric(t("gap.kpi.avg_roi"), f"{df_opps['roi_pct'].mean():.1f}%" if len(df_opps) else "—")
    col3.metric(t("gap.kpi.top_gap"), f"{df_opps['gap_pct'].max():.1f}%" if len(df_opps) else "—")

    st.divider()
    st.subheader(t("gap.table.header"))

    display_df = df_opps[["card", "title", "jp_price", "kr_price", "gap_pct", "roi_pct", "volume_jp", "risk", "profit_per_card"]].copy()
    # Localize risk column
    display_df["risk"] = display_df["risk"].apply(risk_label)
    display_df.columns = [
        t("gap.col.card"), t("gap.col.title"),
        t("gap.col.jp_price"), t("gap.col.kr_price"),
        t("gap.col.gap"), t("gap.col.roi"),
        t("gap.col.volume"), t("gap.col.risk"), t("gap.col.profit"),
    ]

    st.dataframe(
        display_df,
        use_container_width=True,
        column_config={
            t("gap.col.jp_price"): st.column_config.NumberColumn(format="¥%d"),
            t("gap.col.kr_price"): st.column_config.NumberColumn(format="₩%d"),
            t("gap.col.gap"): st.column_config.NumberColumn(format="%.1f%%"),
            t("gap.col.roi"): st.column_config.NumberColumn(format="%.1f%%"),
            t("gap.col.profit"): st.column_config.NumberColumn(format="₩%d"),
        },
        hide_index=True,
    )

    st.divider()
    col_l, col_r = st.columns(2)

    with col_l:
        st.subheader(t("gap.scatter.title"))
        # Build localized color map
        risk_color_map = {
            risk_label("low"): "#00CC88",
            risk_label("medium"): "#FFD700",
            risk_label("high"): "#FF4B4B",
        }
        scatter_df = df_filtered.copy()
        scatter_df["risk_label"] = scatter_df["risk"].apply(risk_label)
        fig = px.scatter(
            scatter_df,
            x="gap_pct",
            y="roi_pct",
            size="volume_jp",
            color="risk_label",
            hover_name="card",
            color_discrete_map=risk_color_map,
            labels={"gap_pct": t("gap.scatter.x"), "roi_pct": "ROI (%)"},
        )
        fig.add_vline(x=15, line_dash="dash", line_color="gray", annotation_text=t("gap.scatter.vline"))
        fig.add_hline(y=0, line_dash="dash", line_color="gray", annotation_text="ROI 0%")
        fig.update_layout(height=350, margin=dict(t=20, b=20), legend_title_text="")
        st.plotly_chart(fig, use_container_width=True)

    with col_r:
        st.subheader(t("gap.simulator.title"))
        monthly_cards = st.slider(t("gap.simulator.slider"), 10, 500, 100, step=10)
        avg_profit = df_opps["profit_per_card"].mean() if len(df_opps) else 0
        monthly_profit = int(avg_profit * monthly_cards)

        st.metric(t("gap.simulator.avg_profit"), fmt_krw(int(avg_profit)))
        st.metric(
            t("gap.simulator.monthly"),
            fmt_krw(monthly_profit),
            t("gap.simulator.monthly.delta", n=monthly_cards),
        )
        capital = df_opps["jp_price"].mean() * monthly_cards if len(df_opps) else 0
        st.metric(t("gap.simulator.capital"), f"¥{int(capital):,}")
        st.info(t("gap.simulator.info"))


# ══════════════════════════════════════════════════════════════════════════════
# PAGE 3 — Card Search
# ══════════════════════════════════════════════════════════════════════════════
elif page == t("sidebar.menu.search"):
    st.header(t("search.header"), divider="gray")

    gap_df = get_price_gap_data()
    card_list = gap_df["card"].tolist()

    selected = st.selectbox(t("search.selectbox"), card_list)

    if selected:
        row = gap_df[gap_df["card"] == selected].iloc[0]

        col1, col2, col3, col4 = st.columns(4)
        col1.metric(t("search.metric.jp_price"), fmt_jpy(row["jp_price"]))
        col2.metric(t("search.metric.kr_price"), fmt_krw(row["kr_price"]))
        col3.metric(t("search.metric.gap"), f"{row['gap_pct']:.1f}%")
        col4.metric("ROI", f"{row['roi_pct']:.1f}%", delta_color="normal" if row["roi_pct"] > 0 else "inverse")

        st.divider()
        col_l, col_r = st.columns([2, 1])

        with col_l:
            st.subheader(t("search.chart.history"))
            hist = get_price_history(selected)
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=hist["date"],
                y=hist["jp_price"],
                mode="lines+markers",
                line=dict(color="#FF4B4B", width=2),
                marker=dict(size=4),
                name=t("search.chart.market_price"),
            ))
            fig.add_hline(
                y=row["jp_price"],
                line_dash="dot",
                line_color="#aaa",
                annotation_text=t("search.chart.current"),
            )
            fig.update_layout(
                yaxis_title=t("search.chart.y_axis"),
                xaxis_title="",
                height=320,
                margin=dict(t=10, b=10),
            )
            st.plotly_chart(fig, use_container_width=True)

        with col_r:
            st.subheader(t("search.card_info"))
            with st.container(border=True):
                st.markdown(f"{t('search.info.card_name')}  \n{row['card']}")
                st.markdown(f"{t('search.info.title')}  \n{row['title']}")
                st.markdown(f"{t('search.info.volume')}  \n{row['volume_jp']:,} {t('search.info.volume.unit')}")
                st.markdown(f"{t('search.info.risk')}  \n{risk_badge(row['risk'])}")
                st.markdown(f"{t('search.info.profit')}  \n{fmt_krw(row['profit_per_card'])}")

            if row["roi_pct"] >= 15:
                st.success(t("search.verdict.buy"))
            elif row["roi_pct"] >= 0:
                st.warning(t("search.verdict.watch"))
            else:
                st.error(t("search.verdict.skip"))
