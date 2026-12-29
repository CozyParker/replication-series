# Runs parts of the authors' own R code and saves full-precision results.
# usage: Rscript 01_authors.R <package>/code/estimate <private work folder> <output folder>
# The work folder receives one row per woman (never published). The output folder gets results only.
a <- commandArgs(TRUE); work <- normalizePath(a[2]); out <- normalizePath(a[3]); setwd(a[1])
suppressPackageStartupMessages({library(tidyverse); library(fixest); library(rio); library(car)})
source("setup-params.R"); source("../build/setup-factors.R"); source("../build/setup-lasso.R")

d  <- read_csv(clean_gateway, show_col_types = FALSE)
r2 <- paste0("r2_arrangement_", c("time", "child", "timechild", "office"))
outcomes <- c("r2_tu_start", "r2_less_flex_r1", "r2_more_flex_r1", r2)
pick <- function(x) unique(unlist(lapply(outcomes, function(o) lasso_select(x, o, lasso_candidate_pool))))
groups <- list(all = d, never = filter(d, ws1_a13_resp_empl_never == 1), worked = filter(d, ws1_a13_resp_empl_never == 0))
res <- list(); chosen <- list()
for (g in names(groups)) {
  x <- groups[[g]]; sel <- pick(x)
  chosen[[g]] <- tibble(group = g, control = sel)
  M <- model.matrix(as.formula(paste("~", paste(sel, collapse = "+"))), model.frame(as.formula(paste("~", paste(sel, collapse = "+"))), x, na.action = na.pass))[, -1, drop = FALSE]
  colnames(M) <- paste0("c", seq_len(ncol(M)))
  write_csv(cbind(hid = x$hid, as.data.frame(M)), file.path(work, paste0("controls_", g, ".csv")))
  for (k in c("no", "yes")) {
    f <- paste("r2_tu_start ~ r2_less_flex_r1 + r2_more_flex_r1 +", paste(c(r2, if (k == "yes") sel), collapse = "+"), "| strata_control")
    t <- summary(feols(as.formula(f), x, vcov = "hetero"))$coeftable[1:2, ]
    res[[paste(g, k)]] <- tibble(group = g, controls = k, row = c("more flexible first", "equal or less"), b = t[, 1], se = t[, 3 - 1], p = t[, 4], n = nrow(x))
  }
}
write_csv(bind_rows(res), file.path(out, "authors_table2.csv")); write_csv(bind_rows(chosen), file.path(out, "authors_controls.csv"))

# Figure 3: inflexible second jobs, narrowest and broadest meaning of flexible
arr <- c("Flex", "Time", "Child", "Timechild", "Office")
fo <- c("r2_tu_start", paste0("r1_arrangement_", tolower(arr)))
fig <- list()
for (g in c("never", "worked")) for (k in 1:4) {
  x <- filter(groups[[g]], r2_arrangement %in% arr[(k + 1):5])
  x$fl <- as.numeric(x$r1_arrangement %in% arr[1:k]); x$inf <- as.numeric(x$r1_arrangement %in% arr[(k + 1):5])
  sel <- unique(unlist(lapply(fo, function(o) lasso_select(x, o, lasso_candidate_pool))))
  m <- feols(as.formula(paste("r2_tu_start ~", paste(c("fl", "inf", sel), collapse = "+"), "| strata_control")), x, vcov = "hetero")
  lh <- linearHypothesis(m, "fl - inf = 0", vcov = vcov(m)); ct <- summary(m)$coeftable
  mm <- function(i) mean(x$r2_tu_start[i])
  fig[[paste(g, k)]] <- tibble(group = g, flexible_kinds = k, flexible = mm(x$fl == 1), inflexible = mm(x$inf == 1), none = mm(x$fl + x$inf == 0),
    p_flex_none = ct["fl", 4], p_flex_inflex = lh$`Pr(>Chisq)`[2], p_inflex_none = ct["inf", 4], n = nrow(x))
}
write_csv(bind_rows(fig), file.path(out, "authors_figure3.csv"))

# Attitudes after round 1 (index, standard deviations)
h <- readRDS(clean_gatts)
att <- function(x, name) {
  sel <- lasso_select(x, "gatts_klk_es", gatts_pool("gatts_klk_es"))
  m <- feols(as.formula(paste("gatts_klk_es ~", paste(c("treatment_b", sel), collapse = "+"), "| strata_control")), x, vcov = "hetero")
  t <- summary(m)$coeftable["treatment_b", ]; tibble(group = name, b = t[1], se = t[2], p = t[4], n = m$nobs)
}
write_csv(bind_rows(att(h, "all"), att(filter(h, gatts_b_klk == 0), "more traditional"), att(filter(h, gatts_b_klk == 1), "less traditional")), file.path(out, "authors_attitudes.csv"))
