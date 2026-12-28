# Second program: base R. Reads 02_data/clean/for_r.csv, writes 04_outputs/r_check.csv
a <- commandArgs(trailingOnly = FALSE); root <- dirname(dirname(normalizePath(sub("--file=", "", a[grep("--file=", a)]))))
d <- read.csv(file.path(root, "02_data/clean/for_r.csv"))
f <- ~ ln_gdp + ln_ypc + inf + ln_exr + gbl + mdb + factor(year)
hc <- function(m, X, u, W, g = NULL) { A <- solve(crossprod(X, X * W)); S <- X * u; n <- nrow(X); k <- ncol(X)
  if (is.null(g)) { B <- crossprod(S) * n / (n - k) } else { S <- rowsum(S, g); G <- nrow(S); B <- crossprod(S) * G / (G - 1) }
  sqrt(diag(A %*% B %*% A)) }
out <- NULL
for (k in c("OLS on logs", "PPML on dollars", "PPML on logs")) {
  y <- if (k == "PPML on dollars") d$inv else d$ln_inv
  m <- if (k == "OLS on logs") lm(update(f, y ~ .), d) else suppressWarnings(glm(update(f, y ~ .), quasipoisson, d, control = glm.control(epsilon = 1e-12, maxit = 100)))
  X <- model.matrix(m); mu <- fitted(m); W <- if (k == "OLS on logs") rep(1, nrow(X)) else mu
  s <- hc(m, X, y - mu, W); q <- hc(m, X, y - mu, W, d$country)
  out <- rbind(out, data.frame(model = k, coef = coef(m)["mdb"], se_robust = s["mdb"], se_country = q["mdb"], N = nrow(X))) }
write.csv(out, file.path(root, "04_outputs/r_check.csv"), row.names = FALSE); print(out)
