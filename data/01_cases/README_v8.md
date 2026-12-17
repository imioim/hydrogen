fsQCA v8 (2026-12-17)
- 분석 대상 45건: IEA 데이터베이스의 해상풍력 연계 47건에서 실체·전력원 미확인 3건과 해상풍력 연계가 아닌 6건(육상 시험 터빈 설비 2건 포함)을 빼고,
  구상·타당성 조사 단계 69건 가운데 2026-06-30 이전의 중단·보류·허가 불허가 확인된 7건을 더했다.
  Nordsee Two 풍력단지의 4MW 수전해 설비는 풍력단지에 딸린 시험 설비여서 분석 대상으로 보지 않았다.
- 조건: PORT, GRID, OFFTAKE, INTEGRATION(물리적 통합; 종전 LOCAL을 대체), SMALL, SUPPORT. 결과 OUT은 상업 규모 성립(실증 0.4).
- 결과: 성립의 충분조건이 되는 조합 없음(행 64 0.644, 행 60 0.697, 행 62 0.489; 기준을 넘는 행은 행 8).
  중단의 중간해 GRID*~OFFTAKE + ~PORT*~OFFTAKE*~INTEGRATION*~SUPPORT (일관성 0.971, PRI 0.965, 피복도 0.456).
- 파일: european_cases_coding_v7.xlsx(57건 코딩표), fsqca_input_v8.csv(입력), fsqca_run_v8.R(실행),
  result_v8.txt(본 분석·단계별 분석·강건성 출력), screening_concept_feasibility_2026-12.csv, screening_non_offshore_label_2026-12.csv.
- 실행: fsqca_input_v8.csv가 있는 폴더에서 Rscript fsqca_run_v8.R (QCA 3.26.4).
- 같은 파일과 설명 페이지: https://imioim.github.io/h2study  (v6 이하 파일은 이력으로 남긴다.)
