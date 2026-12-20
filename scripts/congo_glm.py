"""Penalized Poisson GLM with cluster-robust and profile-likelihood inference.
Pure numpy/scipy. Written for a response that is a MASS (non-integer), which is
what an areal point-process observation produces: one event spread over the units
its record could refer to."""
import numpy as np
from scipy import optimize, stats


def _eta(X, b, off):
    return X @ b + off


def nll(b, X, y, off, prior_sd, pen_mask):
    """Negative log-likelihood of the Poisson point-process approximation, plus a
    Gaussian prior on the non-intercept coefficients. Terms in y! are dropped: they
    do not depend on b and are undefined for non-integer y."""
    e = _eta(X, b, off)
    e = np.clip(e, -700.0, 700.0)
    ll = np.sum(y * e - np.exp(e))
    pen = 0.5 * np.sum(pen_mask * (b / prior_sd) ** 2)
    return -ll + pen


def grad(b, X, y, off, prior_sd, pen_mask):
    e = np.clip(_eta(X, b, off), -700.0, 700.0)
    r = y - np.exp(e)
    g = -(X.T @ r)
    g += pen_mask * b / prior_sd ** 2
    return g


def hess(b, X, y, off, prior_sd, pen_mask):
    e = np.clip(_eta(X, b, off), -700.0, 700.0)
    mu = np.exp(e)
    H = X.T @ (X * mu[:, None])
    H[np.diag_indices_from(H)] += pen_mask / prior_sd ** 2
    return H


def fit(X, y, off, prior_sd=2.5, pen_mask=None, b0=None):
    X = np.asarray(X, dtype='float64'); y = np.asarray(y, dtype='float64')
    off = np.asarray(off, dtype='float64')
    k = X.shape[1]
    if pen_mask is None:                 # intercept unpenalized by default
        pen_mask = np.ones(k, dtype='float64'); pen_mask[0] = 0.0
    pen_mask = np.asarray(pen_mask, dtype='float64')
    if b0 is None:
        b0 = np.zeros(k)
        tot = y.sum()
        if tot > 0:
            b0[0] = np.log(tot / np.sum(np.exp(off)))
    r = optimize.minimize(nll, b0, args=(X, y, off, prior_sd, pen_mask),
                          jac=grad, hess=hess, method='trust-ncg',
                          options={'maxiter': 1000, 'gtol': 1e-10})
    if not r.success:
        r = optimize.minimize(nll, b0, args=(X, y, off, prior_sd, pen_mask),
                              jac=grad, method='L-BFGS-B',
                              options={'maxiter': 5000, 'ftol': 1e-14})
    b = r.x
    H = hess(b, X, y, off, prior_sd, pen_mask)
    try:
        cov = np.linalg.inv(H)
    except np.linalg.LinAlgError:
        cov = np.linalg.pinv(H)
    return {'beta': b, 'cov': cov, 'nll': float(r.fun), 'converged': bool(r.success),
            'X': X, 'y': y, 'off': off, 'prior_sd': prior_sd, 'pen_mask': pen_mask}


def cluster_cov(res, groups):
    """Sandwich covariance clustered on `groups`. Units repeat across years, so the
    rows of one unit are not independent and naive standard errors are too small."""
    X, y, off = res['X'], res['y'], res['off']
    b, bread = res['beta'], res['cov']
    e = np.clip(_eta(X, b, off), -700.0, 700.0)
    s = (y - np.exp(e))[:, None] * X
    g = np.asarray(groups)
    order = np.argsort(g, kind='stable')
    gs, ss = g[order], s[order]
    bounds = np.r_[0, np.flatnonzero(np.diff(gs)) + 1, len(gs)]
    meat = np.zeros((X.shape[1], X.shape[1]))
    for i in range(len(bounds) - 1):
        u = ss[bounds[i]:bounds[i + 1]].sum(axis=0)
        meat += np.outer(u, u)
    n_g = len(bounds) - 1
    adj = n_g / max(n_g - 1, 1)
    return bread @ (adj * meat) @ bread


def profile_ci(res, j, level=0.95, span=8.0, n=60):
    """Profile-likelihood interval for coefficient j. At a handful of events the Wald
    interval is unreliable because the log-likelihood is not quadratic; the profile
    interval follows the actual curvature."""
    X, y, off = res['X'], res['y'], res['off']
    pm, psd = res['pen_mask'], res['prior_sd']
    b_hat, nll_hat = res['beta'], res['nll']
    crit = 0.5 * stats.chi2.ppf(level, 1)
    se = float(np.sqrt(max(res['cov'][j, j], 1e-12)))
    keep = [i for i in range(X.shape[1]) if i != j]

    def prof(v):
        Xr, oj = X[:, keep], off + v * X[:, j]
        if not keep:
            e = np.clip(oj, -700, 700)
            return -(np.sum(y * e - np.exp(e))) + 0.5 * (v / psd) ** 2 * pm[j]
        sub = fit(Xr, y, oj, prior_sd=psd, pen_mask=pm[keep])
        return sub['nll'] + 0.5 * (v / psd) ** 2 * pm[j]

    def f(v):
        return prof(v) - nll_hat - crit

    out = []
    for sign in (-1.0, 1.0):
        lo, hi = b_hat[j], b_hat[j] + sign * span * max(se, 1e-3)
        if f(hi) < 0:
            out.append(np.nan); continue
        try:
            out.append(float(optimize.brentq(f, lo, hi, xtol=1e-6, maxiter=200)))
        except Exception:
            out.append(np.nan)
    return out[0], out[1]
