# Rebuild theory tests T1, T2 and T5 in R and compare them with 04_outputs/theory_tests.csv
suppressMessages({library(lme4); library(clubSandwich)})
d <- read.csv("../02_data/clean/theory_for_r.csv")
p <- read.csv("../04_outputs/theory_tests.csv"); p <- p[p$sample == "one row per project", ]
ctl <- "D97_02+D03_08+D09_13+DWind+DHydroL+DHydroS+DWaste+DBiogas+DBiomass+DGeothermal+LogCap"
reg <- "+DEurope+DAsia+DAmerica"
d$r <- d$TypePPP10 - mean(d$TypePPP10); d$k <- d$Credit - mean(d$Credit)
get <- function(m, v, name, py) {
  se <- sqrt(diag(as.matrix(vcovCR(m, cluster = d$country, type = "CR1"))))
  b <- if (inherits(m, "lm")) coef(m) else fixef(m)
  names(se) <- names(b)
  data.frame(test = name, r_coef = b[[v]], r_se = se[[v]], py_coef = py$coef, py_se = py$se_country)
}
f <- function(s) lmer(as.formula(s), d, REML = FALSE)
o <- rbind(
  get(f(paste("TypePPP10~Credit+GDPpercap+", ctl, reg, "+(1|country)")), "Credit", "T1", p[p$test == "T1 Risk step on credit", ]),
  get(lm(as.formula(paste("TypePPP10~Credit+GDPpercap+", ctl, "+factor(country)")), d), "Credit", "T2", p[p$test == "T2 Within country", ]),
  get(f(paste("LogPI~r*k+", ctl, reg, "+(1|country)")), "r:k", "T5", p[p$variable == "Risk step x credit", ]))
write.csv(o, "../04_outputs/theory_r_check.csv", row.names = FALSE); print(o, digits = 6)
