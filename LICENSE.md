# 이용 조건 / Licensing

이 저장소의 파일은 작성 주체와 원 출처에 따라 이용 조건이 다릅니다. / Files in this repository carry different terms depending on who created them.

## 1. 저자 작성 파일 — CC BY 4.0

다음 파일은 임정혁(Junghyuk Im)이 작성했으며 [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/) 조건으로 이용할 수 있습니다. 출처(저자, 논문 제목, 저장소 주소)를 표기하면 복제·배포·수정·상업적 이용이 가능합니다.

- 논문 원고 PDF (`paper/`)
- 소개 페이지 (`docs/`)
- 유럽 사례 코딩표, fsQCA 입력 파일, 실행 스크립트(R), 결과·강건성 파일 (`data/01_cases/`의 IEA 원본을 제외한 파일)
- 법령 대조표 (`data/02_legal/`)
- 입지 판정 계산표, 점수표, 가중치 시나리오 (`data/03_site/*.xlsx`)
- LCOH 모형 스크립트(Python), 결과 CSV, 수입 분해수소 도착 단가 산출 시트 (`data/04_lcoh/`의 Renewables.ninja CSV를 제외한 파일)
- 한국 허가 집계, 한국 수전해 코딩표, 제주 자료 정리 (`data/05_korea/`)
- 클러스터 밖 해역 자원표와 지도 (`data/06_other_seas/`)
- 세계 수전해 집계 (`data/07_global/`)
- 저자가 만든 지도 그림 (`figures/wind150m_bathymetry_ulsan_yeongdong.png`)

권장 출처 표기: 임정혁 (2026). '생산지 중심 수소 경제' 명제로 본 한국 그린수소 정책의 공백과 재설계. https://github.com/imioim/hydrogen

## 2. 제3자 자료 — 원 출처의 조건 유지

| 파일 | 출처 | 조건 |
|---|---|---|
| `data/01_cases/IEA_Hydrogen_Production_Projects_Database_2026-06.xlsx`, `IEA_Hydrogen_Infrastructure_Projects_Database_2026-06.xlsx` | IEA, Hydrogen Production and Infrastructure Projects Database (June 2026) | CC BY 4.0. 출처 표기: "IEA (2026), Hydrogen Production and Infrastructure Projects Database, https://www.iea.org/data-and-statistics/data-product/hydrogen-production-and-infrastructure-projects-database, Licence: CC BY 4.0" |
| `data/04_lcoh/wind_*_2019.csv`, `solar_*_2019.csv` | Renewables.ninja (Staffell & Pfenninger 2016; Pfenninger & Staffell 2016), MERRA-2 기반 | CC BY-NC 4.0. 비상업 이용, 출처 표기 |
| `data/03_site/bada/*.txt` | 국립해양조사원, 해양수치모델 전용 수심 BADA2024 | 공공데이터 이용 조건(출처 표기) |
| `data/03_site/msp_zones/*.zip` | 해양수산부, 해양공간관리계획 고시 공간정보(해양공간통합관리정보시스템) | 공공데이터 이용 조건(출처 표기) |
| `figures/kigam_*.png` | 한국지질자원연구원 지오빅데이터 오픈플랫폼 화면 | 참고용 화면 캡처. 재이용 시 원 기관의 조건에 따름 |
| `data/05_korea/jeju_*.csv`, `offshore_permits_*.csv`의 원자료 | 전력거래소 공공데이터, 기후에너지환경부 전기위원회 발전사업 허가대장 | 공공데이터 이용 조건(출처 표기). 집계·정리는 저자 작성(CC BY 4.0) |

제3자 자료를 다시 배포하거나 상업적으로 쓰려면 원 출처의 조건을 따라야 합니다. 저자 작성 파일의 CC BY 4.0은 제3자 자료에 미치지 않습니다.
