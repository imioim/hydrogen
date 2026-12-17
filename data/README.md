# hydrogen — 데이터와 코드 / Data and code

논문: '생산지 중심 수소 경제' 명제로 본 한국 그린수소 정책의 공백과 재설계 — 유럽 해상풍력 연계 수전해 사례의 입지 조건 분석 (울산·동해삼척 클러스터)
Paper: Gaps and redesign of Korea's green hydrogen policy under the 'production-site-centred hydrogen economy' proposition — site conditions of European offshore-wind-linked electrolysis cases, applied to the Ulsan and Donghae–Samcheok clusters.

저자 / Author: 임정혁 (Im Jeong-hyuk), Ajou University.  
기준일 / As of: 2026-12-09 (논문 v6.4). 분석 기준일 / Analysis date: 2026-12-02 (fsQCA v6, LCOH v5·입지별 비교 v6 재계산), 2026-11-29 (한국 현황·클러스터 밖 해역).

학술 논문 PDF는 저작권에 따라 포함하지 않았다. IEA 데이터베이스 원본은 CC BY 4.0으로 공개되어 있어 포함했다.  
Journal article PDFs are not included (copyright). The IEA database files are included under their CC BY 4.0 licence.

## 폴더 구성 / Structure

이 파일은 저장소 `data/` 폴더의 설명이다. 그림 파일(PNG)은 저장소 `figures/` 폴더에 있다. / This file documents the repository's `data/` folder; image files are in `figures/`.

### data/01_cases — 유럽 사례 fsQCA / European cases, fsQCA

현재 분석은 v8(2026-12-17)이다. 분석 대상은 45건(종전 40건에서 육상 시험 터빈 설비 2건 제외, 구상·타당성 조사 단계 69건 가운데 중단이 확인된 7건 편입)이고, 조건은 PORT, GRID, OFFTAKE, INTEGRATION(물리적 통합, 종전 LOCAL 대체), SMALL, SUPPORT, 결과는 상업 규모 성립(실증 0.4)이다. 논문 v6.5의 표 3-4, 4-1~4-7과 부록 A·B는 v8 결과다. 파일: european_cases_coding_v7.xlsx(57건 코딩표), fsqca_input_v8.csv, fsqca_run_v8.R, result_v8.txt, screening_concept_feasibility_2026-12.csv(구상·타당성 69건 선별), screening_non_offshore_label_2026-12.csv, README_v8.md. 같은 파일과 설명이 https://imioim.github.io/h2study 에 있다. / Current analysis is v8 (45 cases; INTEGRATION replaces LOCAL; demonstration scored 0.4). Tables 3-4, 4-1 to 4-7 and Appendices A–B of the paper (v6.5) report v8.

종전 분석은 v6(2026-12-02)다. v6는 v5와 같은 40건·6개 조건(PORT, GRID, OFFTAKE, LOCAL, SMALL, SUPPORT)을 쓰되, OFFTAKE(전용 수요처) 보정 규칙을 "구속력 있는 계약 또는 컨소시엄 구성원이 최종 수요처 1 / 양해각서 0.33 / 없음 0"으로 넓혀 5건(9 Hyoffwind, 30 RWE–ArcelorMittal, 32·34 Gigastack 1·2, 43 NortH2)을 0.33→1로 재코딩했다. 논문 v6.4까지의 표 4-1~4-6과 부록 A·B는 v6 결과다. v2~v5 파일은 이력으로 남긴다. / Current analysis is v6 (same 40 cases and 6 conditions as v5; OFFTAKE recoded to 1 where a consortium member is the end user, 5 cases). Tables 4-1 to 4-6 and Appendices A–B of the paper (v6.4) report v6; v2–v5 files are kept as history.

| 파일 | 내용 | 출처·비고 |
|---|---|---|
| european_cases_coding_v6.xlsx | 47건 코딩표 v6(시트: 코딩표, 코딩 지침, fsQCA 설계, fsQCA 소속값). D1(OFFTAKE) 열과 비고를 v6 규칙으로 갱신 | IEA DB 발췌 + 저자 코딩 |
| fsqca_input_v6.csv | R 입력(40+7건). OFFTAKE 5건 재코딩 외 v5와 같음 | 저자 |
| fsqca_run_v6.R | v6 실행 스크립트. 필요조건, 진리표(0.75/0.5/n≥2), 복잡해·절약해·중간해, 중단(1−OUT), 강건성(0.80·0.85, n≥1, 47건, 휴면·보류 제외 28건) | 저자 |
| result_v6.txt | v6 실행 결과 원문(본 분석·중단·강건성). 논문 표 4-1~4-6, 부록 B | 저자 실행 |
| robustness_v6.txt | 추가 강건성(국가 보조금 0.67/1에 따른 성립해, 7개 조건) | 저자 실행 |
| robustness2_v6.R | 추가 강건성 실행 스크립트(휴면·보류 제외 28건 행당 1건, 규모 경계 1GW, 규모 조건 제외, 국가 보조금 0.67/1에 따른 중단해) | 저자 |
| robustness2_v6.txt | robustness2_v6.R 실행 결과 원문. 논문 표 4-6의 해당 행 | 저자 실행 |
| README_v6.md | v6 변경 요약 | 저자 |

v5 이하 파일:

| 파일 | 내용 | 출처·비고 |
|---|---|---|
| IEA_Hydrogen_Production_Projects_Database_2026-06.xlsx, IEA_Hydrogen_Infrastructure_Projects_Database_2026-06.xlsx | IEA Hydrogen Production and Infrastructure Projects Database, 2026년 6월판 원본. 모집단 추출의 출처 | IEA, CC BY 4.0. https://www.iea.org/data-and-statistics/data-product/hydrogen-production-and-infrastructure-projects-database |
| european_cases_coding_v4.xlsx | 47건 코딩표 v4(시트: 코딩표, 코딩 지침, fsQCA 설계, fsQCA 소속값). 본 분석 40건. 제외 7건: 실체·전력원 미확인 3건(8 HEAL, 14 Lowestoft, 28 Mukran), 해상풍력 연계가 아닌 4건(2 Brande 육상풍력 직결, 3 OceanH2 실험실 규모, 6 Deep Purple 육상 파일럿, 7 HyPilot 계통 전력 시험). 재코딩: 15 SUPPORT 1(IPCEI Waterstof), 18·19 SUPPORT 0.55(니더작센주 보조금)·LOCAL 1(같은 부지 사용), 9 OFFTAKE 0.33(구속력 있는 공급계약 미확인), 24·36 SMALL 0.67(발표 규모 100MW). 21은 덴마크 PtX 입찰 선정 확인으로 0.55 유지, 5는 중단 근거 없어 0.6 유지 | IEA DB에서 발췌한 필드 + 저자 코딩. 근거 URL과 확인일은 '코딩 비고' 열 |
| fsqca_input_v5.csv | R 입력(40+7건). 열은 v4와 같고 ONSHORE 열은 기록용 | 저자 |
| fsqca_run_v5.R | v5 실행 스크립트(6개 조건). 필요조건, 진리표(0.75/0.5/n≥2), 복잡해·절약해·중간해, 중단(1−OUT), 강건성(0.80·0.85, n≥1, 47건, 휴면·보류 제외 28건) | 저자 |
| result_v5.txt, xyplot_offtake_v5.pdf | v5 실행 결과 원문, OFFTAKE–OUT XY 도표 | 이력 |
| fsqca_result_tables_v5.xlsx | v5 결과표(설정, 필요조건, 진리표 성립·중단, 해 전체, 강건성) | 이력 |
| fsqca_input_v4.csv | R 입력 v4(7조건) | 이력 |
| fsqca_run_v4.R, result_v4.txt, fsqca_result_tables_v4.xlsx | v4 스크립트·결과·결과표(7조건) | 이력 |
| european_cases_coding_final.xlsx | v3 코딩표(본 분석 44건, 제외 후보 3건). 2026-11-09 수정: DEMO 8건 성립 소속값 0.8→0.6, 27·35번 비고 보완 | 이력 |
| fsqca_input_v2.csv, fsqca_run_v3.R, result_v3.txt, fsqca_result_tables_v3.xlsx | v3 분석(44건) 입력·스크립트·결과·결과표 | 이력 |

### data/02_legal — 법령 대조 / Legal comparison
| 파일 | 내용 | 출처·비고 |
|---|---|---|
| legal_comparison_v1.xlsx | EU(RED II 27(3), 2023/1184, 2023/1185, RED III) 대 한국(수소법·시행령·인증 고시·해상풍력법·분산에너지법·전기사업법) 조항별 네 기준 판정 | 2026-11-08 확인 사항: 2023/1185 행은 '산정 방법·비교값 94 gCO2eq/MJ'(70% 기준은 RED II Art.25(2)); RED III 조문 Art.22a·25; 직접 PPA 근거 전기사업법 제2조·제7조의2·제16조의5. 11차 전력수급기본계획 행: 2026-11-16 확인 — 수전해 수소 생산의 전력 수요는 수요 전망(EGMS)에 반영, 수전해 설비의 위치·접속은 미반영; 장기 송변전설비계획(2024~2038)에 수전해 없음 |

### data/03_site — 입지 / Site conditions
| 파일 | 내용 | 출처·비고 |
|---|---|---|
| site_assessment_oct2026.xlsx | 10월 판정표(순위표, 가중치 민감도, 연계 조건표 12항목) | 저자. 11월 재계산으로 일부 수치 대체(아래 v2 파일 참조) |
| site_ranking_v2.xlsx | 수정 순위표(울산 88.0 / 삼척 남부 대륙붕 62.0 / 삼척 남부 외측 59.0 / 동해시·삼척 북부 47.0)와 18개 가중치 시나리오 | 저자, 2026-11-08 |
| bathymetry_zoning_v2.xlsx | 네 후보 해역의 수심 분포·해안 거리·영해 안 비율·용도구역 중첩, 60m 이하 띠 분석 | BADA2024 + 해양공간관리계획 고시 공간정보, 저자 계산 |
| zoning_overlap_v1.xlsx | 직사각형 경계 기준 1차 용도구역 중첩(참고) | 저자 |
| wind_resource_cf.xlsx | GWA 3.0 150m 풍속·와이블 모수 집계, IEA 15MW 곡선 총이용률, 손실 17% 가정 순이용률 | Global Wind Atlas 3.0 (DTU/World Bank) 격자에서 저자 집계. GWA 격자 원본 미포함(https://globalwindatlas.info) |
| grid_connection_points.xlsx | 양륙 후보·직선거리·한전ON 연계가능 용량(2026-10-25 조회) | 저자 정리 |
| bada/bada_ulsan.txt, bada/bada_yeongdong.txt | BADA2024 수심 격자 추출(경도·위도·수심) | 국립해양조사원 해양수치모델 전용 수심 BADA2024(150m 격자, 2025.2 공개). 공공데이터 |
| msp_zones/msp_ulsan_zones.zip, msp_gangwon_zones.zip | 해양공간관리계획 고시 공간정보(PRPOS_0100~0900: 어업활동보호/골재·광물/에너지개발/해양관광/환경·생태계관리/연구·교육보전/항만·항행/군사활동/안전관리), WGS84 | 해양공간통합관리정보시스템(msp.go.kr). 울산광역시 계획 2022.5.30 고시, 강원특별자치도 계획 2022.4.25 고시. 공공데이터 |
| ../figures/wind150m_bathymetry_ulsan_yeongdong.png | GWA 150m 풍속과 BADA 60·200m 등수심선 지도 | 저자 작성 |
| ../figures/kigam_*.png | 지오빅데이터 오픈플랫폼 해저지질정보 화면(1:25만 해저지질도 인덱스, 퇴적물 유형분포도 동해, 제20집 강릉–삼척해역 2009, 제21집 울산해역 2011) | 한국지질자원연구원 포털 화면 캡처, 참고용 |

후보 해역 정의(bathymetry_zoning_v2.xlsx '방법' 시트): 울산 부유식 해역 35.30~35.60N·해안 50~72km; 삼척 남부 대륙붕 37.20~37.35N·10~20km; 삼척 남부 외측 37.20~37.35N·20~30km; 동해시·삼척 북부 37.40~37.60N·3~15km. 해안선은 BADA 수심 3m 이하 격자점으로 대신함.

### data/04_lcoh — 수소 단가 / LCOH
| 파일 | 내용 | 출처·비고 |
|---|---|---|
| lcoh_model_v5.py | LCOH 모형(USD, 환율 1,350원/USD, 운전 방식 direct·hybrid·ppa·firm·curtail, cf^a 보정, 발전단가 경로 A 입찰가·B 비용). 논문 5.2절 | 저자 |
| lcoh_results_v5.csv, lcoh_solar_only_v5.csv, lcoh_run_v5.txt | v5 결과(울산·삼척, 경로 A·B, 설비비 4안, 방식·용량비·저장별), 태양광 단독, 실행 출력 | 저자 |
| lcoh_sites_v6.py, lcoh_sites_v6_two_tier.csv, lcoh_sites_v6_run.txt | 입지별 비교 v6: 울산·삼척(부유식) + 추자·진도해남·신안 외해·완도고흥·영광 외해·영광 연안(고정식). 순수 생산비용 기준(경로 B, 고정식 비율 0.736 = NREL 2024 설비비 5,411/7,349)과 정책 가격 기준(경로 A, 고정식 비율 0.971 = 2026 하반기 입찰 상한가 168.937/174.003)을 분리. 서남해·추자 시계열은 울산 2019년 시계열을 목표 순이용률에 맞춰 보정. 논문 5.3·5.4절 | 저자 |
| lcoh_model_v3.py, lcoh_model_v4.py, lcoh_results_v3.csv, lcoh_results_v4.csv, lcoh_solar_only_v4.csv, lcoh_run_v4.txt | v3·v4(환율 1,470원) | 이력 |
| wind_ulsan_2019.csv (35.45N 130.1E, 발전사업허가 해역 안), wind_samcheok_2019.csv (37.31N 129.55E), solar_ulsan_2019.csv (35.5N 129.3E), solar_samcheok_2019.csv (37.4N 129.15E) | 2019년 시간별 이용률, MERRA-2, 풍력 V164 8MW 80m, 태양광 35° 손실 10% | Renewables.ninja (Staffell & Pfenninger 2016; Pfenninger & Staffell 2016). **CC BY-NC 4.0** — 비상업 이용·출처 표기 조건 |
| lcoh_measured_series_v3.xlsx | 입력값·월별 시계열·운전방식·제약전력·하이브리드·벤치마크 | 저자 |
| imported_hydrogen_delivered_cost_v2.xlsx | v2(2026-11-29): 환율 1,350원, 2035년 넷제로(800 USD/kW, 전력 25 USD/MWh)·중앙(1,000 USD/kW, 30 USD/MWh) 열과 2026년 H2Global 1차 경매 기준 열(Fertiglobe €1,000/t NH₃ → 수소 환산 6.12 + 터미널 0.10 → 분해 후 9.00 USD/kg) 추가. 분해 후 단가 2026 9.00 / 2030 5.69·7.23 / 2035 5.05·5.79 USD/kg. 논문 부록 E | 저자 |
| imported_hydrogen_delivered_cost_v1.xlsx | 수입 그린수소 도착 단가(호주 수전해→암모니아→해상 운송→울산 도착→분해). 분해 후 수소 5.69 / 7.23 / 8.92, 암모니아 3.79 / 4.92 / 6.17 USD/kg의 산출 시트(수식 포함). 환율 1,470원 | IEA Global Hydrogen Review 2024 Assumptions Annex의 비용 가정(전해조 2,160→960 USD/kW, 효율 66→69%, O&M 3%, 스택 50,000 h, Haber-Bosch 770 USD/(tNH3/y), 분해 3,050 USD/(tH2/y), 탱커 51,800 t) + 저자 가정(전력 30 USD/MWh, FLH 4,500 h, 터미널 0.10 USD/kg, 분해 전력 0.09 USD/kWh, WACC 7%, 20년). 2030년 두 열(5.69, 7.23)은 적힌 가정으로 재현됨. 2023년 열은 재현되지 않아(해외 생산 LCOH 5.27 대 4.97) 논문의 비교 기준에서 제외. 2030년 중앙 열의 전해조 1,700 USD/kW는 IEA Global Hydrogen Review 2026의 중국 외 2030년 범위(1,500~1,900)의 중간값 |

### data/05_korea — 한국 현황 / Korea status (2026-11-29 추가)
| 파일 | 내용 | 출처·비고 |
|---|---|---|
| offshore_permits_list_2026-10.csv | 발전사업허가대장(2026-10-28)의 해상풍력 106건 36,132MW(취소·반납 8건 3,767MW 포함). 용량은 원허가 기준 | 기후에너지환경부 전기위원회 「3MW초과 발전사업 허가대장」, 저자 추출. 논문 부록 G |
| offshore_permits_by_region_2026-10.csv, offshore_permits_by_year_2026-10.csv | 지역별·연도별 집계 | 저자. 논문 표 3-1 |
| korea_coding_tables_v2.xlsx | K1 해상풍력 106건(추진현황 매칭 28건, 입찰·반납), K2 재생전력 수전해 19건 코딩표(OUT·PORT·GRID·OFFTAKE·LOCAL·SMALL·SUPPORT, 전력원·공급 방식·수요처·출처), K2 코딩 기준. v2: SMALL 구간을 부록 A와 통일, 평창·보령 상태 갱신 | 저자. 논문 표 3-2, 부록 H |
| jeju_wind_hourly_2019-12_2025-12.csv | 제주 풍력 시간별 발전량(두 KPX 자료 병합; 2025년 3월 이후 '급전가능 재생에너지' 재분류로 풍력 열 감소) | 전력거래소 공공데이터, 저자 병합 |
| jeju_wind_curtailment_hourly_2021-01_2024-05.csv, jeju_wind_yearly_summary.csv | 제주 풍력 출력제어 시간별 자료와 연도별 요약(출력제어율 2021 2.2%, 2022 4.3%, 2023 4.9%) | 전력거래소 공공데이터, 저자 집계 |
| jeju_wind_capacity_2024.csv | 제주 풍력 설비 목록(2024-12-31, 25개소 418.89MW). 논문 7.4절은 전력거래소 「2024년 연간 제주지역 전력계통 운영실적」의 422MW를 쓴다 | 공공데이터 |
| h2hub_stats_2026-11-15.xlsx | 수소 생산량·배관·충전소·수소차·전문기업 통계 정리(출처 시트) | 수소경제 종합정보포털 등, 저자 정리 |

### data/06_other_seas — 클러스터 밖 해역 / Seas outside the clusters (2026-11-29 추가)
| 파일 | 내용 | 출처·비고 |
|---|---|---|
| fixed_bottom_table_gwa.csv | 해역별 고정식 가능 면적(≤50m; 순이용률 ≥0.35·≥0.40), 50~60m, 60~200m, 풍속·와이블 A·k, GWA IEC3 용량계수, 순이용률(×0.83), 해안거리 중앙값. 제주 본섬·추자, 신안·영광·부안고창군산·진도해남·완도고흥 | BADA2024 + Global Wind Atlas 3.0, 저자 계산. 논문 표 5-7, 부록 C |
| southwest_fixed_bottom_summary.csv | 서남해 요약 | 저자 |
| jeju_bathymetry_windfarms.png, southwest_bathymetry_windfarms.png | 수심·풍력단지 지도 | 저자 작성 |

격자 원자료(BADA2024 + GWA 결합, 제주 432,538점·서남해 1,321,958점, 약 180MB)는 용량 때문에 저장소에 두지 않았다. 요청 시 제공.

### data/07_global — 세계 수전해 사업 집계 / Global electrolysis summary (2026-11-29 추가)
| 파일 | 내용 | 출처·비고 |
|---|---|---|
| global_electrolysis_by_size_status_2026-06.csv | 규모 구간(<10, 10~100, 100~1,000, ≥1,000MW)별 상태(가동·투자결정·건설·실증·타당성·구상·휴면·보류·취소·폐지) 건수. 용량 기재 2,103건 | IEA DB 2026-06에서 저자 집계. 논문 표 3-3, 부록 I |
| global_operating_100MW_2026-06.csv | 가동 100MW 이상 8건(IEA 기재 필드) | 같음 |
| global_offshorewind_100MW_status_2026-06.csv | 해상풍력 연계 100MW 이상 62건의 상태 분포 | 같음 |

## 재현 / Reproduction
- fsQCA: `Rscript data/01_cases/fsqca_run_v6.R` (fsqca_input_v6.csv와 같은 폴더에서). 입력 CSV가 UTF-8(BOM)이므로 UTF-8 로캘에서 실행한다. Linux/macOS: `LC_ALL=C.UTF-8 Rscript fsqca_run_v6.R`; Windows PowerShell: 실행 전 `$env:LANG="ko_KR.UTF-8"`. 로캘이 맞지 않으면 R이 25행만 읽고 멈춘다.
- LCOH: `python data/04_lcoh/lcoh_model_v5.py` (ninja CSV 4개와 같은 폴더), 입지별 비교 `python data/04_lcoh/lcoh_sites_v6.py`. numpy, pandas 필요.
- 입지: bathymetry_zoning_v2.xlsx '방법' 시트의 절차. geopandas, shapely, scipy 사용.

## 이용 조건 / Licensing
- 저자 작성 파일(코딩표, 스크립트, 결과표, 계산표): CC BY 4.0.
- IEA Hydrogen Production and Infrastructure Projects Database 원본: CC BY 4.0 (IEA 원 라이선스 유지, 출처 표기).
- Renewables.ninja CSV: CC BY-NC 4.0 (원 라이선스 유지).
- BADA2024, 해양공간관리계획 공간정보: 각 기관의 공공데이터 이용 조건에 따름. 출처 표기.
- KIGAM 화면 캡처: 참고용, 원자료는 지오빅데이터 오픈플랫폼(https://data.kigam.re.kr).

## 변경 기록 / Changelog
- 2026-12-17: 논문 v6.5. 유럽 사례 분석을 v8로 교체(45건, 물리적 통합 조건, 실증 0.4). 성립의 충분조건이 되는 조합은 도출되지 않았고 중단의 해는 GRID·~OFFTAKE + ~PORT·~OFFTAKE·~INTEGRATION·~SUPPORT(0.971/0.965/0.456). 초록, 1.4·2장의 건수와 조건 이름, 3.1.1·3.2.1절, 표 3-4·4-1~4-7, 4.1~4.2절, 4.4절 H1 판정, 6.4·6.5·7.1·7.2·7.4절, 부록 A·B를 고쳤다. data/01_cases에 v7 코딩표와 v8 입력·스크립트·결과, 선별표 2종 추가(v6 이하는 이력으로 보존). paper/의 PDF를 v6.5로 교체하고 소개 페이지·README·CITATION.cff 갱신.
- 2026-12-09: 논문 v6.4(v6.3: 4.1.5절 NortH2 1단계 서술 정정, 표 4-6에 국가 보조금 1 상향·수전해 위치 추가 행 반영; v6.4: 표 4-4 절약해·중단해 행, 표 4-3 주, 3.2.1 이분 변수, 3.2.3 용도구역 적합성, 부록 A·B-1 파일명과 R·QCA 판, C-7 시나리오 수, D-4 이용률, G-3 메모 삭제). paper/의 PDF를 v6.4로 교체하고 소개 페이지·README·CITATION.cff의 판 표기 갱신. 추가 강건성 실행(robustness2_v6.R·txt) 추가.
- 2026-12-07: 논문 v6.2 확정. 저장소 이름을 hydrogen으로 바꾸고 소개 페이지(docs/), 논문 PDF(paper/), CITATION.cff, LICENSE.md 추가. data/README의 01_cases 항목을 v6 기준으로 갱신.
- 2026-12-02: fsQCA v6. OFFTAKE 보정 규칙을 컨소시엄 수요처까지 넓혀 5건 재코딩(9, 30, 32, 34, 43). 입력·스크립트·결과·강건성·코딩표 v6 추가.
- 2026-12-02: 울산 풍력 시계열 지점을 허가 사업 해역(35.45N 130.1E)으로 옮기고 LCOH v5·입지별 비교 v6 결과 재계산(울산 혼합 0.5 −0.06~−0.08, 직결 0.5·0.7 +0.01~+0.04 USD/kg; 용량비 1.0·PPA·삼척 변화 없음). 보정 지수 울산 a=0.603→0.635.
- 2026-11-29: fsQCA v5(6개 조건, ONSHORE 제외) 입력·스크립트·결과 추가. LCOH v5(환율 1,350원)·입지별 비교 v6(서남해·추자 고정식, 순수 생산비용·정책 가격 두 기준) 추가. 수입 도착 단가 v2(2026·2035년 열). 05_korea(허가대장 106건 집계, 한국 수전해 19건 코딩표, 제주 풍력·출력제어 시계열), 06_other_seas(고정식 자원표·지도), 07_global(IEA DB 수전해 집계) 신설.
- 2026-11-16: fsQCA v4. 해상풍력 연계가 아닌 4건(2, 3, 6, 7) 제외로 본 분석 40건. 재코딩 6건(9, 15, 18, 19, 24, 36)을 사업자·정부 원자료로 확인해 반영, 5·21은 확인 뒤 유지. 코딩표·입력·스크립트·결과·결과표 v4 추가, v3 파일은 이력으로 보존. IEA DB 원본 2종 추가(CC BY 4.0). 수입 수소 비교 기준에서 2023년 열 제외(가정으로 재현되지 않음). 법령 대조표의 11차 전력수급기본계획 행 확인 사항 기록.
- 2026-11-09: 수입 수소 도착 단가 산출 시트 추가(imported_hydrogen_delivered_cost_v1.xlsx). 코딩표 DEMO 소속값 0.6으로 통일, 27(AquaSector)·35(Dogger Bank) 비고 보완. 입지 v2(BADA·용도구역 재계산, 삼척 남부 외측 수심 점수 0.9→0.7). 비교 기준을 수입 분해수소 하나로 통일.
- 2026-10-26: 코딩표 최종(사유 변경 27→5, 30→2; 휴면 0.3 조정 26·36·37; 제외 8·14·28). LCOH v3(USD, 실측 시계열).
