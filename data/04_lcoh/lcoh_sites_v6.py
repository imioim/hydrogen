# 입지별 LCOH v6 — 울산·삼척(부유식) + 서남해·추자(고정식) 비교, 두 단계(1차 비용 / 2차 정책 가격)
# 실행: python lcoh_sites_v6.py  (같은 폴더에 lcoh_model_v5.py, wind_ulsan_2019.csv, wind_samcheok_2019.csv 필요)
# 결과: lcoh_sites_v6_two_tier.csv
#
# 방법
#  - 모형·설비비·운전 방식은 lcoh_model_v5.py(본 논문 5.2절 모형)와 같다.
#  - 풍력 발전단가 경로(원/kWh, 울산 부유식·순이용률 0.43 기준)
#      1차 비용(B):   2026 195 / 2030 165 / 2035 135  (이근대·임덕오 2024, Moon 외 2025를 순이용률로 환산한 저자 추정; lcoh_model_v5.py의 'B 비용')
#      2차 정책가격(A): 2026 175.100 / 2030 150 / 2035 115 (2026년 부유식 입찰 상한가, 이후 저자 가정; 'A 입찰가')
#  - 고정식 환산 비율
#      1차: 5,411/7,349 = 0.736 (NREL, Cost of Wind Energy Review: 2024 Edition, 기준 발전소 설비비 고정식/부유식, 2023 USD)
#      2차: 168.937/174.003 = 0.971 (2026년 하반기 풍력 고정가격계약 입찰 상한가 고정식/부유식)
#      두 비율을 2030·2035년에도 같게 둔 것은 저자 가정.
#  - 해역별 발전단가 = 기준 경로 × 방식 비율 × 0.43/순이용률 (삼척에 쓴 방식과 같음: 같은 설비비, 이용률 반비례)
#  - 시계열: 울산·삼척은 각 격자의 2019년 시계열(Renewables.ninja). 서남해·추자는 울산 2019년 시계열을
#            목표 순이용률에 맞춰 지수 보정(fit_power)한 것이므로 서해의 계절 분포 차이는 반영되지 않는다.
#  - 순이용률(GWA 150m IEC3 × 0.83): 울산 0.43, 삼척 0.34, 추자 0.43, 진도·해남 0.42, 신안 외해 0.41,
#            완도·고흥 0.39, 영광 외해 0.38, 영광 연안 0.35 (fixed_bottom_table_gwa.csv)
#  - 배관비(C_P) 미포함. 저장은 '압축 현지'.
import os, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'lcoh_model_v5.py'), encoding='utf-8').read().split("if __name__")[0]
g = {'__file__': os.path.join(HERE, 'lcoh_model_v5.py')}; exec(src, g)
I = g['I']; lcoh = g['lcoh']; fit_power = g['fit_power']; load = g['load']; won = g['won']

paths = {'1차 비용(B)':     ({'2026': 195.0,   '2030': 165.0, '2035': 135.0}, 5411/7349),
         '2차 정책가격(A)': ({'2026': 175.100, '2030': 150.0, '2035': 115.0}, 168.937/174.003)}
sites = [('추자도 주변', '고정식', 'wind_ulsan_2019.csv', 0.43), ('울산', '부유식', 'wind_ulsan_2019.csv', 0.43),
         ('진도·해남 서남', '고정식', 'wind_ulsan_2019.csv', 0.42), ('신안 외해', '고정식', 'wind_ulsan_2019.csv', 0.41),
         ('완도·고흥 남해', '고정식', 'wind_ulsan_2019.csv', 0.39), ('영광 외해', '고정식', 'wind_ulsan_2019.csv', 0.38),
         ('영광 연안', '고정식', 'wind_ulsan_2019.csv', 0.35), ('삼척 남부', '부유식', 'wind_samcheok_2019.csv', 0.34)]
rows = []
for s, typ, f, cf in sites:
    raw = load(f); a, adj = fit_power(raw, cf)
    for pn, (base, rf) in paths.items():
        fac = rf if typ == '고정식' else 1.0
        for y in ['2026', '2030', '2035']:
            lw = base[y] * fac * 0.43 / cf
            for mode, ratio in [('direct', 0.7), ('hybrid', 0.5), ('ppa', 1.0)]:
                r = lcoh(adj, mode, I['capex_usd_per_kw'][y], won(lw), ratio, '압축 현지')
                rows.append(dict(tier=pn, site=s, type=typ, cf=cf, year=y, lcoe_won=round(lw, 1),
                                 capex=I['capex_usd_per_kw'][y], mode=mode, ratio=ratio,
                                 lcoh=round(r['lcoh'], 2), cf_elz=round(r['cf_elz'], 3)))
df = pd.DataFrame(rows); df.to_csv(os.path.join(HERE, 'lcoh_sites_v6_two_tier.csv'), index=False)
pd.set_option('display.width', 250)
for pn in paths:
    q = df[df.tier == pn]
    print('\n==', pn); print(q.pivot_table(index=['site', 'type', 'cf'], columns=['mode', 'year'], values='lcoh', sort=False).to_string())
print('\n수입 도착가 기준(USD/kg): 2026 7.8(H2Global 1차 경매 기준 추정) / 2030 7.23(중앙)·5.69(넷제로) / 2035 5.79·5.05(저자 전망, 부록 E 연장)')
