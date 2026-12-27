# Second implementation: refit Models 3 and 13 with lme4 and clubSandwich.
suppressMessages({library(lme4); library(clubSandwich)})
d <- read.csv("../02_data/clean/analysis_for_r.csv"); d$country <- factor(d$country)
ctl <- c("D97_02","D03_08","D09_13","DEurope","DAsia","DAmerica","DWind","DHydroL","DHydroS","DWaste","DBiogas","DBiomass","DGeothermal","LogCap")
fac <- c("DirectNeg","Local","DirectGovSupport","IndirectGovSupport","MDB","WB","Unsolicited","GDPpercap","Checks","RenewEneComp")
out <- NULL
for (m in c(3, 13)) {
  v <- c("TypePPP10", if (m == 13) fac, ctl)
  f <- lmer(reformulate(c(v, "(1|country)"), "LogPI"), d, REML = FALSE, control = lmerControl(optCtrl = list(ftol_abs = 1e-12, xtol_abs = 1e-12)))
  V <- as.matrix(vcovCR(f, cluster = d$country, type = "CR0")); G <- nlevels(d$country)
  out <- rbind(out, data.frame(model = m, variable = names(fixef(f)), coef = fixef(f), se_country = sqrt(diag(V) * G / (G - 1)), loglik = as.numeric(logLik(f))))
}
write.csv(out, "../04_outputs/r_check.csv", row.names = FALSE)
print(out[out$variable == "TypePPP10", ])
p <- read.csv("../04_outputs/estimates.csv"); z <- merge(out, p[p$model %in% c(3, 13), c("model","variable","coef","se_country")], by = c("model","variable"), suffixes = c("_r","_py"), all.x = TRUE)
z <- z[z$variable != "(Intercept)", ]
gap <- max(abs(z$coef_r - z$coef_py), abs(z$se_country_r - z$se_country_py)); cat("largest gap between R and Python:", gap, "\n"); stopifnot(gap < 5e-4)
