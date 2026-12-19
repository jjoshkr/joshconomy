# joshconomy

## VIX 분포와 기간구조 대시보드

- `scripts/build_vix_data.py` — CBOE 공식 이력에서 VIX·VIX3M 일별 종가를 받아 `data/vix_daily.csv`로 합칩니다.
- `data/vix_daily.csv` — `date,vix,vix3m` (VIX 1990-01-02~, VIX3M 2009-09-18~).
- `dashboard/index.html` — 대시보드 페이지 소스. 백분위 기준선, 실제/정규/로그정규 분포 비교,
  VIX÷VIX3M 기준 콘탱고·백워데이션의 역사적 확률과 정규분포 확률을 계산해 그립니다.

데이터 갱신: `python3 scripts/build_vix_data.py`
