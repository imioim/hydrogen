# 추가 강건성 실행 v6 (2026-12-09)
# result_v6.txt·robustness_v6.txt에 출력이 없는 네 가지 실행을 재현한다.
#   (a) 휴면·보류 제외 28건, 행당 최소 1건
#   (b) 규모 경계 1GW: SMALL 0.33(200MW~1GW)을 0.67로 재보정
#   (c) 규모 조건 제외: 5개 조건
#   (d) 공적 지원 보정값 변경(국가·지방정부 보조금 0.55 -> 0.67, 1)에 따른 중단(NOUT) 해
# 실행: fsqca_input_v6.csv가 있는 폴더에서  Rscript robustness2_v6.R
# 출력: robustness2_v6.txt
library(QCA)

sink("robustness2_v6.txt", split = TRUE)
cat("robustness2_v6 — 실행일:", format(Sys.Date()), "\n")

# 입력 파일은 UTF-8(BOM)이고 reason 열에 한글이 있다. Windows·Linux 어느 쪽에서도 읽히도록
# encoding = "UTF-8"로 읽고 첫 열 이름의 BOM을 지운 뒤, 분석에 쓰는 열만 남긴다
# (QCA 3.2x는 데이터에 NA가 있는 열이 있으면 truthTable을 거부한다).
try(invisible(Sys.setlocale("LC_CTYPE", "C.UTF-8")), silent = TRUE)
d <- read.csv("fsqca_input_v6.csv", encoding = "UTF-8", check.names = FALSE,
              stringsAsFactors = FALSE)
names(d)[1] <- sub("^﻿", "", names(d)[1])
conds <- c("PORT","GRID","OFFTAKE","LOCAL","SMALL","SUPPORT")
d <- d[, c("id", "case", "status", "exclude_candidate", conds, "OUT")]
d <- subset(d, exclude_candidate == 0)            # 본 분석 40건
d$NOUT <- 1 - d$OUT
cat("N =", nrow(d), "\n")

# 성립(OUT) 강건성은 fsqca_run_v6.R의 6절과 같은 설정(incl.cut 0.75, pri.cut 없음)
# 중단(NOUT)은 fsqca_run_v6.R의 5절과 같은 설정(incl.cut 0.75, n.cut 2, pri.cut 0.5, dir.exp 0)
run_out <- function(dat, cs, n_cut, label) {
  tt <- truthTable(dat, outcome = "OUT", conditions = cs,
                   incl.cut = 0.75, n.cut = n_cut, show.cases = TRUE)
  cat("\n=== ", label, " truth table ===\n", sep = ""); print(tt)
  cat("\n=== ", label, " parsimonious ===\n", sep = "")
  print(try(minimize(tt, include = "?", details = TRUE)))
  cat("\n=== ", label, " intermediate ===\n", sep = "")
  de <- setNames(rep(1, length(cs)), cs)
  print(try(minimize(tt, include = "?", details = TRUE, dir.exp = de)))
}
run_nout <- function(dat, cs, label) {
  tt <- truthTable(dat, outcome = "NOUT", conditions = cs,
                   incl.cut = 0.75, n.cut = 2, pri.cut = 0.5, show.cases = TRUE)
  cat("\n=== ", label, " NOUT truth table ===\n", sep = ""); print(tt)
  cat("\n=== ", label, " NOUT parsimonious ===\n", sep = "")
  print(try(minimize(tt, include = "?", details = TRUE)))
  cat("\n=== ", label, " NOUT intermediate ===\n", sep = "")
  de <- setNames(rep(0, length(cs)), cs)
  print(try(minimize(tt, include = "?", details = TRUE, dir.exp = de)))
}

# (a) 휴면·보류 제외 28건, 행당 최소 1건 -----------------------------------
d_strict <- subset(d, !(status %in% c("Dormant", "On hold")))
cat("\nstrict N =", nrow(d_strict), "\n")
run_out(d_strict, conds, 1, "(a) strict 28 cases, n.cut=1")

# (b) 규모 경계 1GW: 200MW~1GW(0.33)를 0.67로 ---------------------------------
d_1gw <- d
d_1gw$SMALL[abs(d_1gw$SMALL - 0.33) < 1e-6] <- 0.67
cat("\nSMALL 재보정 건수(0.33 -> 0.67):", sum(abs(d$SMALL - 0.33) < 1e-6), "\n")
run_out(d_1gw, conds, 2, "(b) SMALL boundary 1GW")

# (c) 규모 조건 제외: 5개 조건 -----------------------------------------------
conds5 <- setdiff(conds, "SMALL")
run_out(d, conds5, 2, "(c) 5 conditions, SMALL excluded")

# (d) 공적 지원 보정값 변경에 따른 중단 해 -----------------------------------
for (v in c(0.67, 1)) {
  d_s <- d
  d_s$SUPPORT[abs(d_s$SUPPORT - 0.55) < 1e-6] <- v
  cat("\nSUPPORT 재보정 건수(0.55 ->", v, "):", sum(abs(d$SUPPORT - 0.55) < 1e-6), "\n")
  run_nout(d_s, conds, paste0("(d) SUPPORT 0.55 -> ", v))
}

sink()
cat("\n완료: robustness2_v6.txt 확인\n")
