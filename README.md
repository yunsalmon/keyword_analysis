# Keyword Analysis Tool

Real-time trend keyword analysis solution for gap traders (갭라자) to monitor market trends and identify trading card opportunities.

## Overview

This tool collects and analyzes keyword trend data to surface actionable insights for TCG (Trading Card Game) sellers and marketers. It tracks trending cards, price movements, and demand signals across Japanese and Korean markets.

## Branch Strategy

```
main
 └── dev
      ├── feat/[feature-name]
      └── fix/[issue-name]
```

| Branch | Purpose | Merge Target | Rule |
|--------|---------|-------------|------|
| `main` | Production-ready code only | — | Merge from `dev` via PR only |
| `dev` | Integration branch for ongoing work | `main` | Merge from `feat/*` or `fix/*` via PR |
| `feat/[name]` | New feature development | `dev` | One feature per branch |
| `fix/[name]` | Bug fixes | `dev` | One fix per branch |

### Branch Naming Examples

```bash
feat/mercari-scraper
feat/price-gap-calculator
feat/keyword-dashboard
fix/yahoo-api-timeout
fix/duplicate-card-entries
```

### Workflow

```
1. Branch off dev
   git checkout dev
   git pull origin dev
   git checkout -b feat/your-feature

2. Develop & commit
   git add .
   git commit -m "feat: add mercari price scraper"

3. Push & open PR → dev
   git push origin feat/your-feature

4. After review, merge feat/* → dev
5. When dev is stable, merge dev → main (release)
```

### Commit Message Convention

```
feat:  new feature
fix:   bug fix
data:  data/dataset update
docs:  documentation only
refactor: code change without behavior change
test:  adding or updating tests
```

## Project Structure (planned)

```
keyword_analysis/
├── src/
│   ├── scrapers/        # Mercari, Yahoo Auction data collectors
│   ├── analyzers/       # Gap calculation, trend detection
│   ├── dashboard/       # Streamlit UI (optional)
│   └── utils/           # Shared helpers
├── data/
│   ├── raw/             # Raw scraped data
│   └── processed/       # Cleaned, analysis-ready data
├── notebooks/           # Exploratory analysis
├── tests/
├── requirements.txt
└── README.md
```

## Tech Stack

| Layer | Tool |
|-------|------|
| Language | Python 3.11+ |
| Scraping | Playwright / Apify |
| Analysis | Pandas, NumPy |
| Visualization | Streamlit (optional) |
| Data | Mercari, Yahoo Auction API, 너정다 |

## Getting Started

```bash
# Clone
git clone https://github.com/yunsalmon/keyword_analysis.git
cd keyword_analysis

# Setup (to be added)
pip install -r requirements.txt
```

## Related Projects

- **TCG Market Research** — market analysis driving this tool's data targets
- **Card Game Seller Assist Tool** — downstream consumer of this tool's output

---

*Participants: Seunghwan (solo)*
*Last updated: 2026-03-29*
