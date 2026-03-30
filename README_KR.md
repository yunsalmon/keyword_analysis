# 키워드 분석 툴 (Keyword Analysis Tool)

갭라자가 마케팅에 활용하기 위한 트렌드카드를 실시간으로 확인하기 위한 솔루션.
TCG(트레이딩 카드 게임) 판매자와 마케터를 위해 키워드 트렌드 데이터를 수집·분석하고, 일본·한국 시장의 수요 신호를 포착합니다.

## 브랜치 전략

```
main
 └── dev
      ├── feat/[기능명]
      └── fix/[이슈명]
```

| 브랜치 | 목적 | 머지 대상 | 규칙 |
|--------|------|---------|------|
| `main` | 배포 가능한 안정 코드만 | — | `dev`에서 PR을 통해서만 머지 |
| `dev` | 진행 중인 작업 통합 브랜치 | `main` | `feat/*` 또는 `fix/*`에서 PR 머지 |
| `feat/[이름]` | 신규 기능 개발 | `dev` | 기능 하나당 브랜치 하나 |
| `fix/[이름]` | 버그 수정 | `dev` | 이슈 하나당 브랜치 하나 |

### 브랜치 이름 예시

```bash
feat/mercari-scraper
feat/price-gap-calculator
feat/keyword-dashboard
fix/yahoo-api-timeout
fix/duplicate-card-entries
```

### 작업 흐름

```
1. dev에서 브랜치 분기
   git checkout dev
   git pull origin dev
   git checkout -b feat/기능명

2. 개발 & 커밋
   git add .
   git commit -m "feat: 메루카리 가격 스크래퍼 추가"

3. Push 후 dev로 PR 오픈
   git push origin feat/기능명

4. 리뷰 후 feat/* → dev 머지
5. dev 안정화 후 dev → main 머지 (릴리즈)
```

### 커밋 메시지 규칙

```
feat:     신규 기능
fix:      버그 수정
data:     데이터/데이터셋 업데이트
docs:     문서만 변경
refactor: 동작 변경 없는 코드 개선
test:     테스트 추가 또는 수정
```

## 프로젝트 구조 (계획)

```
keyword_analysis/
├── src/
│   ├── scrapers/        # 메루카리, 야후옥션 데이터 수집
│   ├── analyzers/       # 갭 계산, 트렌드 감지
│   ├── dashboard/       # Streamlit UI (선택)
│   └── utils/           # 공통 유틸리티
├── data/
│   ├── raw/             # 수집 원본 데이터
│   └── processed/       # 정제된 분석용 데이터
├── notebooks/           # 탐색적 분석
├── tests/
├── requirements.txt
└── README.md
```

## 기술 스택

| 레이어 | 도구 |
|--------|------|
| 언어 | Python 3.11+ |
| 스크래핑 | Playwright / Apify |
| 분석 | Pandas, NumPy |
| 시각화 | Streamlit (선택) |
| 데이터 소스 | 메루카리, 야후옥션 API, 너정다 |

## 시작하기

```bash
# 클론
git clone https://github.com/yunsalmon/keyword_analysis.git
cd keyword_analysis

# 환경 설정 (추후 추가 예정)
pip install -r requirements.txt
```

## 연관 프로젝트

- **TCG 시장 조사** — 이 툴의 데이터 수집 방향을 결정하는 시장 분석
- **카드게임 판매자 보조 툴** — 이 툴의 아웃풋을 소비하는 다운스트림 프로젝트

---

*참가자: 승환 (혼자)*
*최종 수정: 2026-03-29*
