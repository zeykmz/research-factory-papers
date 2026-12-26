#!/usr/bin/env python3
"""
Verifier V1 (Exact Rational Interval Arithmetic via fractions.Fraction)
for Brun's constant upper bound C_81a < 415163 / 200000 = 2.075815.

Zero floating-point literals, zero ast.Div ('/'), zero assert statements,
pure Python 3 standard library runnable under `python3 -B -O -I -S`.
"""
from __future__ import annotations

import json
import pathlib
import sys
import time
from fractions import Fraction as Q


def v1_require(cond: bool, msg: str) -> None:
    if not cond:
        raise ValueError(msg)


def v1_q_div(a: Q, b: Q) -> Q:
    v1_require(b != 0, "division by zero")
    return Q(a.numerator * b.denominator, a.denominator * b.numerator)


def v1_q_abs(a: Q) -> Q:
    return -a if a < 0 else a


def v1_round_dn(x: Q, scale: int) -> Q:
    return Q((x.numerator * scale) // x.denominator, scale)


def v1_round_up(x: Q, scale: int) -> Q:
    return Q(-((-x.numerator * scale) // x.denominator), scale)


def v1_fmt_floor(x: Q, digits: int) -> str:
    if x < 0:
        return "-" + v1_fmt_ceil(-x, digits)
    p10 = 10 ** digits
    scaled = (x.numerator * p10) // x.denominator
    return f"{scaled // p10}.{scaled % p10:0{digits}d}"


def v1_fmt_ceil(x: Q, digits: int) -> str:
    if x < 0:
        return "-" + v1_fmt_floor(-x, digits)
    p10 = 10 ** digits
    scaled = (x.numerator * p10 + x.denominator - 1) // x.denominator
    return f"{scaled // p10}.{scaled % p10:0{digits}d}"


def v1_parse_rat(pair: object, name: str) -> Q:
    v1_require(isinstance(pair, list) and len(pair) == 2, f"{name} must be [num, den]")
    num, den = pair[0], pair[1]
    v1_require(
        type(num) is int and type(den) is int and den > 0,
        f"{name} must be [int, positive_int]",
    )
    return Q(num, den)


def v1_load_json_strict(path: pathlib.Path) -> dict:
    def reject_float(s: str) -> None:
        raise ValueError(f"float literal forbidden in JSON: {s}")

    def reject_const(s: str) -> None:
        raise ValueError(f"non-finite JSON constant forbidden: {s}")

    def reject_dups(pairs: list[tuple[str, object]]) -> dict:
        out: dict = {}
        for k, v in pairs:
            if k in out:
                raise ValueError(f"duplicate JSON key: {k}")
            out[k] = v
        return out

    raw = path.read_text(encoding="utf-8")
    obj = json.loads(
        raw,
        parse_float=reject_float,
        parse_constant=reject_const,
        object_pairs_hook=reject_dups,
    )
    v1_require(isinstance(obj, dict), "top-level JSON must be an object")
    return obj


def v1_gcd(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return a


def v1_isqrt_floor(n: int) -> int:
    v1_require(n >= 0, "isqrt_floor domain error")
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + 1) >> 1)
    while True:
        y = (x + n // x) >> 1
        if y >= x:
            return x
        x = y


def v1_isqrt_ceil(n: int) -> int:
    r = v1_isqrt_floor(n)
    return r if r * r == n else r + 1


def v1_iroot_floor(n: int, k: int) -> int:
    v1_require(n >= 0 and k >= 1, "iroot_floor domain error")
    if n < 2 or k == 1:
        return n
    if k == 2:
        return v1_isqrt_floor(n)
    lo = 1
    hi = 1 << ((n.bit_length() + k - 1) // k)
    while lo < hi:
        mid = (lo + hi + 1) >> 1
        if mid ** k <= n:
            lo = mid
        else:
            hi = mid - 1
    return lo


def v1_root_iv(x: Q, k: int, scale: int = 10 ** 14) -> tuple[Q, Q]:
    v1_require(x > 0 and k >= 1, "root_iv domain error")
    sk = scale ** k
    nf = (x.numerator * sk) // x.denominator
    nc = (x.numerator * sk + x.denominator - 1) // x.denominator
    rl = v1_iroot_floor(nf, k)
    rh = v1_iroot_floor(nc, k)
    if rh ** k < nc:
        rh += 1
    lo = Q(rl, scale)
    hi = Q(rh, scale)
    v1_require(lo ** k <= x <= hi ** k, "root_iv soundness failure")
    return lo, hi


def v1_pow_rat_iv(x: Q, p: int, q: int, scale: int = 10 ** 12) -> tuple[Q, Q]:
    v1_require(x > 0 and q >= 1, "pow_rat_iv domain error")
    if p == 0:
        return Q(1, 1), Q(1, 1)
    if p < 0:
        lp, hp = v1_pow_rat_iv(x, -p, q, scale=scale)
        return v1_round_dn(v1_q_div(Q(1, 1), hp), scale), v1_round_up(v1_q_div(Q(1, 1), lp), scale)
    return v1_root_iv(x ** p, q, scale=scale)


def v1_fact(n: int) -> int:
    acc = 1
    for i in range(2, n + 1):
        acc *= i
    return acc


def v1_comb(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    k = min(k, n - k)
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= n - k + i
        den *= i
    return num // den


def v1_log_iv(x: Q, terms: int = 18, scale: int = 10 ** 18) -> tuple[Q, Q]:
    """Rigorous rational enclosure [lo, hi] of ln(x) for x > 0 via 2^k scaling and atanh."""
    v1_require(x > 0, "log_iv requires x > 0")
    k = 0
    m = x
    two = Q(2, 1)
    one = Q(1, 1)
    while m >= two:
        m = v1_q_div(m, two)
        k += 1
    while m < one:
        m = m * two
        k -= 1
    work = scale * 100

    def atanh2_iv(u: Q) -> tuple[Q, Q]:
        w = v1_q_div(u - one, u + one)
        # Enclose w to bounded denominator so powers w^(2j+1) stay compact
        wl = v1_round_dn(w, work)
        wh = v1_round_up(w, work)
        # Since atanh is strictly increasing on (-1, 1), evaluate at wl for lo and wh for hi
        def eval_bound(wb: Q, is_hi: bool) -> Q:
            v1_require(-one < wb < one, "atanh domain error")
            wb2 = v1_round_up(wb * wb, work) if is_hi else v1_round_dn(wb * wb, work)
            # For wb >= 0, all terms >= 0; here u in [1, 2] => wb >= 0!
            v1_require(wb >= 0, "expected wb >= 0 for u in [1, 2]")
            wp = wb
            s_acc = Q(0, 1)
            for j in range(terms):
                t_j = v1_q_div(wp, Q(2 * j + 1, 1))
                s_acc = s_acc + (v1_round_up(t_j, work) if is_hi else v1_round_dn(t_j, work))
                wp = v1_round_up(wp * wb2, work) if is_hi else v1_round_dn(wp * wb2, work)
            if is_hi:
                rem = v1_q_div(wp, Q(2 * terms + 1, 1) * (one - wb2))
                return two * (s_acc + v1_round_up(rem, work))
            return two * s_acc

        return eval_bound(wl, False), eval_bound(wh, True)

    lm_lo, lm_hi = atanh2_iv(m)
    if k == 0:
        return v1_round_dn(lm_lo, scale), v1_round_up(lm_hi, scale)
    l2_lo, l2_hi = atanh2_iv(two)
    if k > 0:
        lo = lm_lo + Q(k, 1) * l2_lo
        hi = lm_hi + Q(k, 1) * l2_hi
    else:
        lo = lm_lo + Q(k, 1) * l2_hi
        hi = lm_hi + Q(k, 1) * l2_lo
    return v1_round_dn(lo, scale), v1_round_up(hi, scale)


def v1_exp_iv(x: Q, terms: int = 16, scale: int = 10 ** 18) -> tuple[Q, Q]:
    """Rigorous rational enclosure [lo, hi] of exp(x) via argument halving and Taylor series."""
    if x < 0:
        lp, hp = v1_exp_iv(-x, terms=terms, scale=scale)
        return v1_round_dn(v1_q_div(Q(1, 1), hp), scale), v1_round_up(v1_q_div(Q(1, 1), lp), scale)
    if x == 0:
        return Q(1, 1), Q(1, 1)
    halvings = 0
    y = x
    while y > Q(1, 2):
        y = v1_q_div(y, Q(2, 1))
        halvings += 1
    work = scale * 100
    yl = v1_round_dn(y, work)
    yh = v1_round_up(y, work)
    sl = Q(1, 1)
    sh = Q(1, 1)
    tpl = Q(1, 1)
    tph = Q(1, 1)
    for j in range(1, terms + 1):
        tpl = v1_round_dn(v1_q_div(tpl * yl, Q(j, 1)), work)
        tph = v1_round_up(v1_q_div(tph * yh, Q(j, 1)), work)
        sl = sl + tpl
        sh = sh + tph
    next_t = v1_round_up(v1_q_div(tph * yh, Q(terms + 1, 1)), work)
    lo = sl
    hi = sh + Q(2, 1) * next_t
    for _ in range(halvings):
        lo = v1_round_dn(lo * lo, work)
        hi = v1_round_up(hi * hi, work)
    return v1_round_dn(lo, scale), v1_round_up(hi, scale)


def v1_pi_iv(scale: int = 10 ** 18) -> tuple[Q, Q]:
    """Machin formula: pi = 16*atan(1/5) - 4*atan(1/239)."""
    def atan_inv_iv(m: int, n_terms: int) -> tuple[Q, Q]:
        m2 = m * m
        s = Q(0, 1)
        p = m
        for j in range(n_terms):
            term = Q(1, (2 * j + 1) * p)
            if j % 2 == 0:
                s = s + term
            else:
                s = s - term
            p *= m2
        nxt = Q(1, (2 * n_terms + 1) * p)
        if n_terms % 2 == 0:
            return s, s + nxt
        return s - nxt, s

    a5_lo, a5_hi = atan_inv_iv(5, 18)
    a239_lo, a239_hi = atan_inv_iv(239, 8)
    lo = Q(16, 1) * a5_lo - Q(4, 1) * a239_hi
    hi = Q(16, 1) * a5_hi - Q(4, 1) * a239_lo
    return v1_round_dn(lo, scale), v1_round_up(hi, scale)


def v1_e2_iv(s: Q, cache: dict[Q, tuple[Q, Q]] | None = None) -> tuple[Q, Q]:
    """Enclosure of E_2(s) = (1/2) * ln((s/2) * coth(s/2)) for s > 0."""
    if cache is not None and s in cache:
        return cache[s]
    v1_require(s > 0, "e2_iv requires s > 0")
    if s <= Q(1, 100):
        res = (Q(0, 1), v1_q_div(s * s, Q(24, 1)))
    elif s >= Q(40, 1):
        ln_lo, ln_hi = v1_log_iv(v1_q_div(s, Q(2, 1)), terms=14, scale=10 ** 14)
        res = (v1_round_dn(v1_q_div(ln_lo, Q(2, 1)), 10 ** 12), v1_round_up(v1_q_div(ln_hi + Q(1, 10 ** 15), Q(2, 1)), 10 ** 12))
    else:
        es_lo, es_hi = v1_exp_iv(s, terms=14, scale=10 ** 14)
        coth_lo = Q(1, 1) + v1_q_div(Q(2, 1), es_hi - Q(1, 1))
        coth_hi = Q(1, 1) + v1_q_div(Q(2, 1), es_lo - Q(1, 1))
        half_s = v1_q_div(s, Q(2, 1))
        ln_lo = v1_log_iv(half_s * coth_lo, terms=14, scale=10 ** 14)[0]
        ln_hi = v1_log_iv(half_s * coth_hi, terms=14, scale=10 ** 14)[1]
        res = (v1_round_dn(v1_q_div(ln_lo, Q(2, 1)), 10 ** 12), v1_round_up(v1_q_div(ln_hi, Q(2, 1)), 10 ** 12))
    if cache is not None:
        cache[s] = res
    return res


def v1_mod210_discrepancy() -> tuple[Q, Q]:
    """Exact exhaustive verification over residues mod 210: B_dec = 53/35, J_0 = 106/35."""
    D = Q(8, 35)
    cnt = 0
    min_e = Q(0, 1)
    max_e = Q(0, 1)
    for r in range(1, 211):
        e_before = Q(cnt, 1) - D * Q(r, 1)
        if e_before < min_e:
            min_e = e_before
        if e_before > max_e:
            max_e = e_before
        if v1_gcd(r, 210) == 1:
            cnt += 1
        e_after = Q(cnt, 1) - D * Q(r, 1)
        if e_after < min_e:
            min_e = e_after
        if e_after > max_e:
            max_e = e_after
    v1_require(cnt == 48, "phi(210) must equal 48")
    B_dec = max(v1_q_abs(min_e), v1_q_abs(max_e))
    J_0 = max_e - min_e
    v1_require(B_dec == Q(53, 35) and J_0 == Q(106, 35), "unexpected mod-210 discrepancy")
    return B_dec, J_0


def v1_gamma_one_third_hi() -> Q:
    """Rigorous rational upper bound on Gamma(1/3) splitting at T = 6."""
    T = Q(6, 1)
    t13_lo, t13_hi = v1_root_iv(T, 3, scale=10 ** 12)
    s_hi = Q(0, 1)
    tp = Q(1, 1)
    fact = 1
    for k in range(31):
        if k > 0:
            tp = tp * T
            fact *= k
        coef = v1_q_div(tp, Q(fact, 1) * (Q(k, 1) + Q(1, 3)))
        if k % 2 == 0:
            s_hi = s_hi + coef * t13_hi
        else:
            s_hi = s_hi - coef * t13_lo
    em6_hi = v1_exp_iv(Q(-6, 1), terms=16)[1]
    tail_hi = v1_q_div(em6_hi, t13_lo * t13_lo)
    return v1_round_up(s_hi + tail_hi, 10 ** 10)


def v1_zeta_210_hi(p_num: int, p_den: int, N_sum: int = 100) -> Q:
    sig = Q(p_num, p_den)
    v1_require(sig > Q(1, 1), "zeta_210_hi requires s > 1")
    s_hi = Q(0, 1)
    for n in range(1, N_sum + 1):
        s_hi = s_hi + v1_pow_rat_iv(Q(n, 1), -p_num, p_den, scale=10 ** 10)[1]
    n_half = Q(2 * N_sum + 1, 2)
    tail_hi = v1_q_div(v1_pow_rat_iv(n_half, p_den - p_num, p_den, scale=10 ** 10)[1], sig - Q(1, 1))
    z_hi = v1_round_up(s_hi + tail_hi, 10 ** 10)
    prod210 = Q(1, 1)
    for pr in (2, 3, 5, 7):
        pr_lo = v1_pow_rat_iv(Q(pr, 1), -p_num, p_den, scale=10 ** 10)[0]
        prod210 = prod210 * (Q(1, 1) - pr_lo)
    return v1_round_up(z_hi * prod210, 10 ** 10)


def v1_e0_interval_on(al: Q, ar: Q, A_lo: Q, A_hi: Q, e2_cache: dict[Q, tuple[Q, Q]]) -> tuple[Q, Q]:
    """Rigorous signed interval [lo, hi] enclosing E_0(x) for ALL x in [al, ar] (0 < al <= ar)."""
    one = Q(1, 1)
    D = Q(8, 35)
    div105 = ((1, 1), (3, -1), (5, -1), (7, -1), (15, 1), (21, 1), (35, 1), (105, -1))
    q_bound = Q(5, 1) * ar * ar
    lo = -q_bound
    hi = q_bound

    # Method 1: monotonic E_2 inclusion-exclusion
    if ar <= Q(4, 1):
        lo1 = Q(0, 1)
        hi1 = Q(0, 1)
        for j, mu in div105:
            jl_lo, jl_hi = v1_e2_iv(Q(j, 1) * al, e2_cache)
            jr_lo, jr_hi = v1_e2_iv(Q(j, 1) * ar, e2_cache)
            if mu > 0:
                lo1 = lo1 + v1_q_div(jl_lo, Q(j, 1))
                hi1 = hi1 + v1_q_div(jr_hi, Q(j, 1))
            else:
                lo1 = lo1 - v1_q_div(jr_hi, Q(j, 1))
                hi1 = hi1 - v1_q_div(jl_lo, Q(j, 1))
        if lo1 > lo:
            lo = lo1
        if hi1 < hi:
            hi = hi1

    # Method 2: r(x) + tail (accurate for al >= 1/4)
    if al >= Q(1, 4):
        eal_hi = v1_exp_iv(-al, terms=12, scale=10 ** 12)[1]
        ear_lo = v1_exp_iv(-ar, terms=12, scale=10 ** 12)[0]
        ln_al_lo = v1_log_iv(al, terms=12, scale=10 ** 12)[0]
        ln_ar_hi = v1_log_iv(ar, terms=12, scale=10 ** 12)[1]
        r_lo = ear_lo + D * (ln_al_lo - A_hi)
        r_hi = eal_hi + D * (ln_ar_hi - A_lo)
        e11_hi = v1_exp_iv(Q(-11, 1) * al, terms=12, scale=10 ** 12)[1]
        e2_hi = v1_exp_iv(Q(-2, 1) * al, terms=12, scale=10 ** 12)[1]
        tail_hi = v1_q_div(e11_hi, Q(11, 1) * (one - e2_hi))
        lo2 = r_lo
        hi2 = r_hi + tail_hi
        if lo2 > lo:
            lo = lo2
        if hi2 < hi:
            hi = hi2

    v1_require(lo <= hi, "empty interval in v1_e0_interval_on")
    return v1_round_dn(lo, 10 ** 10), v1_round_up(hi, 10 ** 10)


def v1_primes_in(lo: int, hi: int) -> list[int]:
    out: list[int] = []
    for n in range(lo, hi + 1):
        if n < 2:
            continue
        ok = True
        d = 2
        while d * d <= n:
            if n % d == 0:
                ok = False
                break
            d += 1
        if ok:
            out.append(n)
    return out


def v1_certify_c_half(
    cs: list[Q],
    lams: list[Q],
    z_min: Q,
    A_lo: Q,
    A_hi: Q,
    I_const_lo: Q,
    I_const_hi: Q,
    b_lo: Q,
    J0: Q,
    e_lo: Q,
    t0: Q,
    t_end: Q,
    step_fac: Q,
    P_split: int,
    N_zeta: int,
    P0_euler: int,
) -> dict[str, Q]:
    """
    Certifies from scratch in exact rational arithmetic:
      |G_W(z)/b - log(z) - A - I_W| <= C_half * z^(-1/2)   for all z >= z_min,
    where G_W(z) = sum_{d in D} W(d/z)/kappa(d), W(x) = sum_j c_j exp(-lam_j x), sum_j c_j = 1.
    """
    one = Q(1, 1)
    two = Q(2, 1)
    D = Q(8, 35)
    v1_require(sum(cs, Q(0, 1)) == one, "sum(cs) must equal 1")
    for lam in lams:
        v1_require(lam >= one, "all lam_j must be >= 1 for tail bound")

    # Small-x quadratic bound: |E_W(x)| <= C_quad * x^2
    c_quad = Q(5, 1) * sum((v1_q_abs(c) * l * l for c, l in zip(cs, lams)), Q(0, 1))

    # Build t-grid covering [t0, t_end]
    t_grid: list[Q] = [t0]
    while True:
        nxt = v1_round_up(t_grid[-1] * step_fac, 10 ** 4)
        if nxt >= t_end:
            t_grid.append(t_end)
            break
        t_grid.append(nxt)

    # Tail on [t_end, inf): for x = t^2 >= t_end^2,
    #   E_W(x) = D*(log x - A - I_W) + sum_j c_j * (e^(-lam_j x) + tail(lam_j x)).
    # Require 2*log(t_end) > 1 + A_hi + I_const_hi so (D*(2*log t - A - I_W) + tail_eps)/t^2 is strictly decreasing!
    ln_tend_lo, ln_tend_hi = v1_log_iv(t_end, terms=16)
    v1_require(two * ln_tend_lo > one + A_hi + I_const_hi, "tail monotonicity condition 2*log(t_end) > 1 + A + I_W failed")
    tend_sq = t_end * t_end
    tail_eps = Q(0, 1)
    for c, lam in zip(cs, lams):
        u_min = lam * tend_sq
        eu_hi = v1_exp_iv(-u_min, terms=16)[1]
        e11_hi = v1_exp_iv(Q(-11, 1) * u_min, terms=16)[1]
        e2_hi = v1_exp_iv(Q(-2, 1) * u_min, terms=16)[1]
        t_j = eu_hi + v1_q_div(e11_hi, Q(11, 1) * (one - e2_hi))
        tail_eps = tail_eps + v1_q_abs(c) * t_j
    tail_eps = v1_round_up(tail_eps, 10 ** 12)

    # Enclose |E_W(x)| on each [t_i^2, t_{i+1}^2] using signed interval combination
    e2_cache: dict[Q, tuple[Q, Q]] = {}
    Ms: list[Q] = []
    F_raw: list[Q] = []
    for i in range(len(t_grid) - 1):
        tl = t_grid[i]
        tr = t_grid[i + 1]
        al = tl * tl
        ar = tr * tr
        lo_w = Q(0, 1)
        hi_w = Q(0, 1)
        for c, lam in zip(cs, lams):
            el, eh = v1_e0_interval_on(lam * al, lam * ar, A_lo, A_hi, e2_cache)
            if c >= 0:
                lo_w = lo_w + c * el
                hi_w = hi_w + c * eh
            else:
                lo_w = lo_w + c * eh
                hi_w = hi_w + c * el
        m_i = max(v1_q_abs(lo_w), v1_q_abs(hi_w))
        q_cap = c_quad * ar * ar
        if q_cap < m_i:
            m_i = q_cap
        m_i = v1_round_up(m_i, 10 ** 10)
        Ms.append(m_i)
        F_raw.append(v1_round_up(v1_q_div(m_i, al), 10 ** 10))

    # Tail edge at t_end: g(t_end) = (D*(2*log(t_end) - A_lo - I_const_lo) + tail_eps) / t_end^2
    A_eff_lo = A_lo + I_const_lo
    A_eff_hi = A_hi + I_const_hi
    g_end_hi = v1_round_up(v1_q_div(D * (two * ln_tend_hi - A_eff_lo) + tail_eps, tend_sq), 10 ** 10)

    # Construct least unimodal majorant F_uni >= F_raw with edges >= c_quad*t0^2 and g_end_hi
    i_pk = 0
    for i in range(1, len(F_raw)):
        if F_raw[i] > F_raw[i_pk]:
            i_pk = i
    F_uni = list(F_raw)
    f0_edge = c_quad * t0 * t0
    if F_uni[0] < f0_edge:
        F_uni[0] = f0_edge
    for i in range(1, i_pk + 1):
        if F_uni[i] < F_uni[i - 1]:
            F_uni[i] = F_uni[i - 1]
    if F_uni[-1] < g_end_hi:
        F_uni[-1] = g_end_hi
    for i in range(len(F_uni) - 2, i_pk, -1):
        if F_uni[i] < F_uni[i + 1]:
            F_uni[i] = F_uni[i + 1]
    if i_pk > 0 and F_uni[i_pk] < F_uni[i_pk - 1]:
        F_uni[i_pk] = F_uni[i_pk - 1]
    if i_pk + 1 < len(F_uni) and F_uni[i_pk] < F_uni[i_pk + 1]:
        F_uni[i_pk] = F_uni[i_pk + 1]

    # Explicit unimodality & majorization check
    for i in range(len(F_uni)):
        v1_require(F_uni[i] >= F_raw[i], "F_uni majorization failed")
    for i in range(i_pk):
        v1_require(F_uni[i] <= F_uni[i + 1], "F_uni pre-peak monotonicity failed")
    for i in range(i_pk, len(F_uni) - 1):
        v1_require(F_uni[i] >= F_uni[i + 1], "F_uni post-peak monotonicity failed")
    v1_require(F_uni[0] >= f0_edge and F_uni[-1] >= g_end_hi, "F_uni boundary check failed")

    # Integral I_B of f_uni(t) on [0, inf)
    I_0 = v1_q_div(c_quad * (t0 ** 3), Q(3, 1))
    I_mid = Q(0, 1)
    for i in range(len(F_uni)):
        I_mid = I_mid + F_uni[i] * (t_grid[i + 1] - t_grid[i])
    I_tail = v1_q_div(D * (two * ln_tend_hi + two - A_eff_lo) + tail_eps, t_end)
    I_B = v1_round_up(I_0 + I_mid + I_tail, 10 ** 10)
    V_plus = F_uni[i_pk]

    # Global bounds C_34 >= sup_{x>0} |E_W(x)|/x^(3/4) and C_14 >= sup_{x>0} |E_W(x)|/x^(1/4)
    t0_sq = t0 * t0
    C_34 = c_quad * v1_pow_rat_iv(t0_sq, 5, 4, scale=10 ** 10)[1]
    C_14 = c_quad * v1_pow_rat_iv(t0_sq, 7, 4, scale=10 ** 10)[1]
    for i in range(len(Ms)):
        tl = t_grid[i]
        tl_12_lo = v1_root_iv(tl, 2, scale=10 ** 10)[0]
        tl_32_lo = tl * tl_12_lo
        c34_i = v1_q_div(Ms[i], tl_32_lo)
        c14_i = v1_q_div(Ms[i], tl_12_lo)
        if c34_i > C_34:
            C_34 = c34_i
        if c14_i > C_14:
            C_14 = c14_i
    exp_34_lo = v1_exp_iv(Q(3, 4) * A_eff_lo, terms=14)[0]
    exp_14_lo = v1_exp_iv(Q(1, 4) * A_eff_lo, terms=14)[0]
    tend_12_lo = v1_root_iv(t_end, 2, scale=10 ** 10)[0]
    c34_tail = v1_q_div(D, Q(3, 4) * e_lo * exp_34_lo) + v1_q_div(tail_eps, t_end * tend_12_lo)
    c14_tail = v1_q_div(D, Q(1, 4) * e_lo * exp_14_lo) + v1_q_div(tail_eps, tend_12_lo)
    C_34 = v1_round_up(max(C_34, c34_tail), 10 ** 10)
    C_14 = v1_round_up(max(C_14, c14_tail), 10 ** 10)

    # Euler products S_lin(3/4), S_lin(1/2), S_d(1)
    small_euler = v1_primes_in(11, P0_euler)

    def prod_upper(c_num: int, a_num: int, a_den: int) -> Q:
        sig_num = a_num + a_den
        sig_den = a_den
        z210_hi = v1_zeta_210_hi(sig_num, sig_den, N_sum=N_zeta)
        P_sig_hi = v1_log_iv(z210_hi, terms=16)[1]
        head_log_hi = Q(0, 1)
        head_p_lo = Q(0, 1)
        for pr in small_euler:
            pr_a_lo = v1_pow_rat_iv(Q(pr, 1), a_num, a_den, scale=10 ** 10)[0]
            term_hi = v1_q_div(Q(c_num, 1), pr_a_lo * Q(pr - 2, 1))
            head_log_hi = head_log_hi + v1_log_iv(one + term_hi, terms=12)[1]
            head_p_lo = head_p_lo + v1_pow_rat_iv(Q(pr, 1), -sig_num, sig_den, scale=10 ** 10)[0]
        tail_p_hi = max(Q(0, 1), P_sig_hi - head_p_lo)
        log_tot_hi = v1_round_up(head_log_hi + Q(c_num * P0_euler, P0_euler - 2) * tail_p_hi, 10 ** 10)
        return v1_round_up(v1_exp_iv(log_tot_hi, terms=16)[1], 10 ** 10)

    Sl_34 = prod_upper(2, 1, 4)
    Sl_12 = prod_upper(2, 1, 2)
    Sd_1 = prod_upper(2, 1, 1)
    z32_210 = v1_zeta_210_hi(3, 2, N_sum=N_zeta)

    U_val = v1_round_up(J0 * V_plus, 10 ** 10)
    W_val = v1_round_up(C_14 * z32_210, 10 ** 10)
    K_err = v1_root_iv(U_val * U_val * W_val, 3, scale=10 ** 10)[1]

    # Exact small-prime split for d=1, a=p in [11, P_split]
    split_primes = v1_primes_in(11, P_split) if P_split >= 11 else []
    sub_34_lo = Q(0, 1)
    sum_lin_small = Q(0, 1)
    sum_rgt_small = Q(0, 1)
    for pr in split_primes:
        pr_14_hi = v1_pow_rat_iv(Q(pr, 1), 1, 4, scale=10 ** 10)[1]
        sub_34_lo = sub_34_lo + v1_q_div(two, pr_14_hi * Q(pr - 2, 1))
        sum_lin_small = sum_lin_small + Q(pr, pr - 2)
        sum_rgt_small = sum_rgt_small + Q(1, pr - 2)

    z12_lo = v1_root_iv(z_min, 2, scale=10 ** 10)[0]
    z14_lo = v1_root_iv(z_min, 4, scale=10 ** 10)[0]
    z32_lo = z_min * z12_lo

    t_a1 = v1_q_div(c_quad, z32_lo * b_lo)
    t_main = v1_q_div(D * I_B * Sl_12 * Sd_1, b_lo)
    t_r11 = v1_q_div(U_val, z12_lo * b_lo)

    rem_lin = max(Q(0, 1), Sl_34 - one - sub_34_lo)
    rem_rgt = max(Q(0, 1), Sl_12 * Sl_34 - one - sub_34_lo)

    t_lin = v1_q_div(two * c_quad * sum_lin_small, z32_lo * b_lo) + v1_q_div(C_34 * rem_lin, z14_lo * b_lo)
    t_rgt = v1_q_div(two * U_val * sum_rgt_small, z12_lo * b_lo) + v1_q_div(K_err * rem_rgt, z14_lo * b_lo)

    C_half = v1_round_up(t_a1 + t_lin + t_main + t_r11 + t_rgt, 10 ** 8)
    return {
        "I_B": I_B,
        "V_plus": V_plus,
        "C_34": C_34,
        "C_14": C_14,
        "C_half": C_half,
        "t_main": v1_round_up(t_main, 10 ** 8),
        "t_rgt": v1_round_up(t_rgt, 10 ** 8),
        "t_lin": v1_round_up(t_lin, 10 ** 8),
    }


class V1Poly(dict):
    def __add__(self, other):
        res = V1Poly(self)
        for k, v in v1_as_poly(other).items():
            res[k] = res.get(k, Q(0, 1)) + v
        return res

    __radd__ = __add__

    def __neg__(self):
        return V1Poly({k: -v for k, v in self.items()})

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        res = V1Poly()
        for (i, j), v in self.items():
            for (k, l), w in v1_as_poly(other).items():
                idx = (i + k, j + l)
                res[idx] = res.get(idx, Q(0, 1)) + v * w
        return res

    __rmul__ = __mul__

    def scale_div(self, denom: Q):
        return self * v1_q_div(Q(1, 1), denom)

    def __pow__(self, n: int):
        res = v1_as_poly(Q(1, 1))
        for _ in range(n):
            res = res * self
        return res


def v1_as_poly(v) -> V1Poly:
    return v if isinstance(v, V1Poly) else V1Poly({(0, 0): Q(v)})


def v1_check_poly_nonneg_in_x(p: V1Poly, y_max: Q, name: str) -> None:
    by_x: dict[int, list[tuple[int, Q]]] = {}
    for (i, j), coef in p.items():
        if coef != 0:
            by_x.setdefault(i, []).append((j, coef))
    for i, terms in by_x.items():
        j_min = min(j for j, _ in terms)
        lo = Q(0, 1)
        for j, coef in terms:
            dj = j - j_min
            if dj == 0:
                lo = lo + coef
            elif coef < 0:
                lo = lo + coef * (y_max ** dj)
        v1_require(lo >= 0, f"polynomial {name} x^{i} not nonnegative on (0, y_max]")


def v1_verify_certificate(
    cert: dict,
    use_positive_control: bool = False,
    overrides: dict | None = None,
) -> dict:
    one = Q(1, 1)
    two = Q(2, 1)

    ext = cert["external_inputs"]
    V = v1_parse_rat(ext["V"], "V")
    h = v1_parse_rat(ext["h"], "h")
    B_rem = v1_parse_rat(ext["B_rem_upper"], "B_rem_upper")
    C = v1_parse_rat(ext["C_twin_upper"], "C_twin_upper")
    W_wheel = ext["wheel_W"]
    v1_require(type(W_wheel) is int and W_wheel == 105, "wheel_W must be 105")
    v1_require(V == Q(43399, 1000) and h == Q(35, 100), "external (V, h) mismatch")
    v1_require(B_rem >= Q(184158884967281558953693, 10 ** 23), "B_rem_upper understated")
    v1_require(C >= Q(1320324, 10 ** 6), "C_twin_upper understated")

    params = cert["parameters"]
    if use_positive_control:
        pc = cert["positive_control_v2"]
        lam = Q(1, 1)
        t = v1_parse_rat(pc["t"], "pc.t")
        a = v1_parse_rat(pc["a"], "pc.a")
        B0 = v1_parse_rat(pc["B0"], "pc.B0")
        x0_b = v1_parse_rat(pc["x0_b"], "pc.x0_b")
        x1_b = v1_parse_rat(pc["x1_b"], "pc.x1_b")
        x0_r = v1_parse_rat(pc["x0_r"], "pc.x0_r")
        x1_r = v1_parse_rat(pc["x1_r"], "pc.x1_r")
        target_ub = v1_parse_rat(pc["target_upper_bound"], "pc.target_upper_bound")
    else:
        lam = v1_parse_rat(cert["sieve_weight"]["lambda"], "lambda")
        t = v1_parse_rat(params["t"], "t")
        a = v1_parse_rat(params["a"], "a")
        B0 = v1_parse_rat(params["B0"], "B0")
        x0_b = v1_parse_rat(params["x0_b"], "x0_b")
        x1_b = v1_parse_rat(params["x1_b"], "x1_b")
        x0_r = v1_parse_rat(params["x0_r"], "x0_r")
        x1_r = v1_parse_rat(params["x1_r"], "x1_r")
        target_ub = v1_parse_rat(cert["target_upper_bound"], "target_upper_bound")

    P_split = params["P_split"]
    M_ramp = params["M_ramp"]
    step_fac = Q(params["t_grid_num"], params["t_grid_den"])
    t0 = v1_parse_rat(params["t0"], "t0")
    t_end = v1_parse_rat(params["t_end"], "t_end")
    N_zeta = params["N_zeta"]
    P0_euler = params["P0_euler"]

    c_half1_override: Q | None = None
    c_half2_override: Q | None = None
    if overrides:
        if "lam" in overrides:
            lam = overrides["lam"]
        if "t" in overrides:
            t = overrides["t"]
        if "a" in overrides:
            a = overrides["a"]
        if "B0" in overrides:
            B0 = overrides["B0"]
        if "x0_b" in overrides:
            x0_b = overrides["x0_b"]
        if "x1_b" in overrides:
            x1_b = overrides["x1_b"]
        if "x0_r" in overrides:
            x0_r = overrides["x0_r"]
        if "x1_r" in overrides:
            x1_r = overrides["x1_r"]
        if "target_ub" in overrides:
            target_ub = overrides["target_ub"]
        if "c_half1_override" in overrides:
            c_half1_override = overrides["c_half1_override"]
        if "c_half2_override" in overrides:
            c_half2_override = overrides["c_half2_override"]

    v1_require(type(P_split) is int and 0 <= P_split <= 200, "P_split out of range")
    v1_require(type(M_ramp) is int and 1 <= M_ramp <= 512, "M_ramp out of range")
    v1_require(step_fac > one and t0 > 0 and t_end > t0, "invalid t-grid params")
    v1_require(Q(1, 20) <= t <= Q(1, 1), "t out of valid range [0.05, 1.0]")
    v1_require(Q(51, 100) <= a <= Q(99, 100), "a out of (0.5, 1)")
    v1_require(Q(2, 100) <= B0 <= Q(1, 1), "B0 out of valid range")
    v1_require(x0_b >= two and x0_r >= two, "x0 tangent points must be >= 2")
    v1_require(x1_b >= one and x1_r >= one, "x1 tangent points must be >= 1")
    v1_require(B0 < x0_r, "B0 < x0_r required for Pr monotonicity")

    # Sieve weight coefficients:
    #   lam == 1 => single exponential W(x) = exp(-x)
    #   lam > 1  => hypoexponential survival W_lam(x) = (lam*exp(-x) - exp(-lam*x)) / (lam - 1)
    v1_require(lam >= one, "lambda must be >= 1")
    if lam == one:
        c1 = one
        cs1 = [one]
        lams1 = [one]
        cs2 = [one]
        lams2 = [two]
        I1_lo, I1_hi = Q(0, 1), Q(0, 1)
        ln2_lo, ln2_hi = v1_log_iv(two)
        I2_lo, I2_hi = -ln2_hi, -ln2_lo
    else:
        c1 = v1_q_div(lam, lam - one)
        c2 = v1_q_div(-one, lam - one)
        cs1 = [c1, c2]
        lams1 = [one, lam]
        cs2 = [c1 * c1, two * c1 * c2, c2 * c2]
        lams2 = [two, one + lam, two * lam]
        ln_lam_lo, ln_lam_hi = v1_log_iv(lam)
        I1_lo = v1_q_div(ln_lam_lo, lam - one)
        I1_hi = v1_q_div(ln_lam_hi, lam - one)
        ln2_lo, ln2_hi = v1_log_iv(two)
        ln1p_lo, ln1p_hi = v1_log_iv(one + lam)
        ln2l_lo, ln2l_hi = v1_log_iv(two * lam)
        # I2 = -(c1^2*ln(2) + 2*c1*c2*ln(1+lam) + c2^2*ln(2*lam)), note 2*c1*c2 < 0
        c12_neg = two * c1 * c2
        v1_require(c12_neg < 0, "expected c1*c2 < 0")
        I2_lo = -(c1 * c1 * ln2_hi + c12_neg * ln1p_lo + c2 * c2 * ln2l_hi)
        I2_hi = -(c1 * c1 * ln2_lo + c12_neg * ln1p_hi + c2 * c2 * ln2l_lo)

    D = Q(8, 35)
    delta = Q(5, 16)
    b_lo = v1_q_div(delta, C)
    F0 = Q(16, 1) * v1_q_div(C, delta) * v1_q_div(C, delta)

    # 1. Exact mod-210 discrepancy and fundamental constants
    B_dec, J0 = v1_mod210_discrepancy()

    A_lo = Q(0, 1)
    A_hi = Q(0, 1)
    for pr in (2, 3, 5, 7):
        lp_lo, lp_hi = v1_log_iv(Q(pr, 1))
        A_lo = A_lo + v1_q_div(lp_lo, Q(pr - 1, 1))
        A_hi = A_hi + v1_q_div(lp_hi, Q(pr - 1, 1))

    lnt_lo, lnt_hi = v1_log_iv(t)
    ln3_lo, ln3_hi = v1_log_iv(Q(3, 1))
    ln105_lo, ln105_hi = v1_log_iv(Q(105, 1))
    pi_lo, pi_hi = v1_pi_iv()
    lnpi_lo = v1_log_iv(pi_lo)[0]
    e_lo = v1_exp_iv(one)[0]
    ev4_lo, ev4_hi = v1_exp_iv(v1_q_div(V, Q(4, 1)))

    z0_lo = v1_round_dn(t * ev4_lo, 10 ** 10)
    z0_hi = v1_round_up(t * ev4_hi, 10 ** 10)
    v1_require(z0_lo >= Q(4000, 1), "z0 >= 4000 required")

    # Verify Gamma+pole sign condition W_lam(1/z0) >= 2*delta = 5/8:
    # Since W_lam(x) >= 1 - x (in fact >= e^(-x) >= 1 - x for lam >= 1), 1 - 1/z0_lo >= 5/8:
    v1_require(one - v1_q_div(one, z0_lo) >= two * delta, "W_lam(1/z0) >= 2*delta failed")

    # Verify Section 2 prime-divisibility tail error < 10^(-10) * b * E_v:
    # For v >= V: (n - 2)/z >= (e^V - 2)/(t*e^(V/4)) = (e^(3V/4) - 2*e^(-V/4))/t >= 10^10 >> 200
    e3v4_lo = ev4_lo ** 3
    min_ratio = v1_q_div(e3v4_lo - two, t)
    v1_require(min_ratio >= Q(10 ** 10, 1), "Section 2 ratio (n-2)/z too small")
    # Tail <= 2*c1*(1 + z)*e^(-(n-2)/z) <= 2*c1*(1 + z0_hi)*e^(-100)*E_v (since (n-2)/z >= 100 + (v-V)/8 + log(z/z0))
    em100_hi = v1_exp_iv(Q(-100, 1), terms=16)[1]
    extra_err = Q(1, 10 ** 10)
    v1_require(two * c1 * (one + z0_hi) * em100_hi < extra_err * b_lo, "Section 2 tail bound failed")

    # 2. Certify direct z^(-1/2) weight-sum error theorem for BOTH W and W^2
    ws1 = v1_certify_c_half(
        cs1, lams1, z0_lo, A_lo, A_hi, I1_lo, I1_hi, b_lo, J0, e_lo,
        t0, t_end, step_fac, P_split, N_zeta, P0_euler,
    )
    ws2 = v1_certify_c_half(
        cs2, lams2, z0_lo, A_lo, A_hi, I2_lo, I2_hi, b_lo, J0, e_lo,
        t0, t_end, step_fac, P_split, N_zeta, P0_euler,
    )
    C_half_1 = ws1["C_half"]
    C_half_2 = ws2["C_half"]
    if c_half1_override is not None:
        v1_require(c_half1_override >= C_half_1, "c_half1_override below certified C_half_1")
        C_half_1 = c_half1_override
    if c_half2_override is not None:
        v1_require(c_half2_override >= C_half_2, "c_half2_override below certified C_half_2")
        C_half_2 = c_half2_override

    z0_sqrt_lo = v1_root_iv(z0_lo, 2, scale=10 ** 12)[0]
    err_G1 = v1_round_up(v1_q_div(C_half_1, z0_sqrt_lo), 10 ** 12)
    err_G2 = v1_round_up(v1_q_div(Q(4, 1) * C_half_2, z0_sqrt_lo), 10 ** 12)

    # 3. Exact rational eta_0 <= 4*(A + ln(t) + I_1) and dI_0 <= eta_0 - 4*(A + ln(t) + I_2)
    eta_lo_raw = Q(4, 1) * (A_lo + lnt_lo + I1_lo)
    eta2_hi_raw = Q(4, 1) * (A_hi + lnt_hi + I2_hi)
    eta0 = v1_round_dn(eta_lo_raw, 10 ** 12)
    dI0 = v1_round_dn(eta0 - eta2_hi_raw, 10 ** 12)
    v1_require(eta0 > 0 and dI0 > 0 and V + eta0 - dI0 > 0, "expected eta0 > 0, dI0 > 0, V+eta0-dI0 > 0")

    # Shift c such that v*(v + eta0)^2 >= (v + c)^3 for all v >= V
    lo_c, hi_c = 0, 10 * 10 ** 6
    while lo_c < hi_c:
        mid = (lo_c + hi_c + 1) >> 1
        c_try = Q(mid, 10 ** 6)
        if V * (V + eta0) * (V + eta0) >= (V + c_try) ** 3:
            lo_c = mid
        else:
            hi_c = mid - 1
    c = Q(lo_c, 10 ** 6)
    q2 = two * eta0 - Q(3, 1) * c
    q1 = eta0 * eta0 - Q(3, 1) * c * c
    val_V = V * (V + eta0) * (V + eta0) - (V + c) ** 3
    der_V = two * q2 * V + q1
    v1_require(q2 > 0 and der_V > 0 and val_V >= 0, "cubic inequality v*(v+eta0)^2 >= (v+c)^3 failed")
    U = V + c

    denom_eps = one - v1_q_div(Q(4, 1) * (err_G1 + extra_err), V + eta0)
    v1_require(denom_eps > 0, "denom_eps nonpositive")
    eps_exact = v1_q_div(one, denom_eps * denom_eps) - one
    eps = v1_round_up(eps_exact, 10 ** 10)
    v1_require(v1_q_div(one, denom_eps * denom_eps) <= one + eps, "eps upper bound failed")

    # 4. Main term P_0 using exact F(v) = (1 + eps*E_v)/(v*(v + eta0)^2)
    L = V + h
    # Verify g(v) = (v + eta0 - dI0)/(v*(v + eta0)^2) is strictly decreasing on [V, L]:
    # Numerator of -g'(v) is 2*v^2 + (2*eta0 - 3*dI0)*v + eta0*(eta0 - dI0).
    # For v >= V: check quadratic > 0 via min at V (since 4*V + 2*eta0 - 3*dI0 > 0)
    v1_require(Q(4, 1) * V + two * eta0 - Q(3, 1) * dI0 > 0, "g'(v) derivative check failed")
    v1_require(
        two * V * V + (two * eta0 - Q(3, 1) * dI0) * V + eta0 * (eta0 - dI0) > 0,
        "g(v) strict decrease on [V, L] failed",
    )
    v1_require(V + eta0 - dI0 > 0, "g(v) positivity failed")

    # Upper Riemann sum for I_ramp = int_V^L R(v)*g(v) dv on M_ramp subintervals:
    # Since g is strictly decreasing on [v_k, v_{k+1}] and R >= 0:
    #   int_{v_k}^{v_{k+1}} R(v)*g(v) dv <= g(v_k) * int_{v_k}^{v_{k+1}} R(v) dv,
    # where int_0^s (3*u^2 - 2*u^3) du = s^3 - (1/2)*s^4.
    I_ramp_hi = Q(0, 1)
    for k in range(M_ramp):
        sk = Q(k, M_ramp)
        sk1 = Q(k + 1, M_ramp)
        vk = V + h * sk
        gk = v1_q_div(vk + eta0 - dI0, vk * (vk + eta0) * (vk + eta0))
        ant_k = sk ** 3 - v1_q_div(sk ** 4, two)
        ant_k1 = sk1 ** 3 - v1_q_div(sk1 ** 4, two)
        int_R_k = h * (ant_k1 - ant_k)
        I_ramp_hi = I_ramp_hi + gk * int_R_k
    I_ramp_hi = v1_round_up(I_ramp_hi, 10 ** 14)

    # Exact closed-form tail: int_L^inf (v + eta0 - dI0)/(v*(v+eta0)^2) dv
    #   = ((eta0 - dI0)/eta0^2) * ln(1 + eta0/L) + dI0 / (eta0 * (L + eta0))
    ln_ratio_lo, ln_ratio_hi = v1_log_iv(one + v1_q_div(eta0, L), terms=20)
    tail_coef = v1_q_div(eta0 - dI0, eta0 * eta0)
    ln_term = tail_coef * (ln_ratio_hi if tail_coef >= 0 else ln_ratio_lo)
    I_tail_hi = v1_round_up(
        ln_term + v1_q_div(dI0, eta0 * (L + eta0)),
        10 ** 14,
    )

    # Error integrals in P_0: using 1/(v*(v+eta0)^2) <= 1/u^3 and (v+eta0-dI0)/(v*(v+eta0)^2) <= 1/u^2:
    # Wait: verify (v + eta0 - dI0)/(v*(v+eta0)^2) <= 1/u^2 for all v >= V!
    # Equivalent to (v + eta0 - dI0)*(v + c)^2 <= v*(v + eta0)^2:
    # Since (v+c)^3 <= v*(v+eta0)^2, it suffices that v + eta0 - dI0 <= v + c, i.e., eta0 - dI0 <= c!
    # Verify eta0 - dI0 <= c explicitly!
    v1_require(eta0 - dI0 <= c, "eta0 - dI0 <= c required for eps*I_2 bound")

    s0 = v1_q_div(Q(8, 1), U)

    def exp_int(j: int) -> Q:
        denom_1 = one + Q(j, 1) * s0
        return v1_q_div(Q(8, 1), U ** j) * (
            v1_q_div(one, denom_1) + v1_q_div(Q(j, 1) * s0 * s0, denom_1 * denom_1)
        )

    pole = Q(8, 1) * C * (
        I_ramp_hi
        + I_tail_hi
        + eps * exp_int(2)
        + err_G2 * (one + eps) * exp_int(3)
    )

    # 5. First factor A (identical to Gu Section 4.1)
    M_val_lo = v1_round_dn(B0 * z0_lo, 10 ** 10)
    M_val_hi = v1_round_up(B0 * z0_hi, 10 ** 10)
    ln_M_lo = v1_log_iv(v1_q_div(M_val_lo, two * t))[0]
    ln_M_hi = v1_log_iv(v1_q_div(M_val_hi, two * t))[1]
    l0_lo = c + Q(4, 1) * ln_M_lo
    l0_hi = c + Q(4, 1) * ln_M_hi
    v1_require(l0_lo > Q(8, 1), "l0 > 8 required for concavity of u_m^3")

    z_psi = Q(1, 4) + v1_q_div(a, two)
    z3 = z_psi + Q(3, 1)
    psi_hi = (
        v1_log_iv(z3)[1]
        - v1_q_div(one, two * z3)
        - v1_q_div(one, z_psi)
        - v1_q_div(one, z_psi + one)
        - v1_q_div(one, z_psi + two)
    )
    c8_hi = v1_round_up(v1_q_div(ln105_hi, two) + v1_q_div(ln3_hi, Q(15, 1)), 10 ** 12)
    k0 = v1_q_div(c, two) - two * lnt_hi - c8_hi + lnpi_lo - psi_hi
    v1_require(k0 > 0 and l0_lo > Q(3, 1) * k0 and Q(1, 2) - v1_q_div(k0, l0_hi) > 0, "k0 range check failed")

    sig = Q(1, 2) + a
    diag_c = v1_q_div(v1_q_div(one, sig) + v1_q_div(one, sig - one), two)
    first = v1_q_div(
        D * D * (
            v1_q_div(one, Q(8, 1) * l0_lo)
            - v1_q_div(k0, Q(8, 1) * l0_hi * l0_hi)
            - v1_q_div(one - v1_q_div(two * k0, l0_lo), two * (l0_hi + Q(4, 1)) * (l0_hi + Q(4, 1)))
        )
        + (v1_q_div(two * B_dec * D, M_val_lo) + v1_q_div(B_dec * B_dec, M_val_lo * M_val_lo))
        * v1_q_div(Q(1, 2) - v1_q_div(k0, l0_hi), l0_lo * l0_lo)
        + (v1_q_div(D, two * M_val_lo) + v1_q_div(B_dec, M_val_lo * M_val_lo))
        * v1_q_div(diag_c, l0_lo ** 3),
        two * a,
    )

    # 6. Second factor B via exact log-concave 1D discrepancy
    ah = a - Q(1, 2)
    rho_min = -v1_q_div(one, V) - v1_q_div(two, V + eta0) - v1_q_div(eps, Q(8, 1))
    rho_prime_max = v1_q_div(one, V * V) + v1_q_div(two, (V + eta0) * (V + eta0)) + v1_q_div(eps, Q(64, 1))
    alpha_rho = v1_q_div(U, V + eta0)
    v1_require(ah + rho_min > 0, "H >= 0 condition (a - 1/2 + rho_min > 0) violated")
    v1_require(ah - v1_q_div(Q(3, 1) * alpha_rho, U) > 0, "bulk H - 3*alpha_rho*y > 0 violated")

    # Eq. (15) exact rational enclosure at w0 = 125/12
    w0 = Q(125, 12)
    c_gamma = Q(3, 250)
    ln_w0_hi = v1_log_iv(w0)[1]
    c_psi0_hi = v1_round_up(
        v1_q_div(ln_w0_hi, two) + v1_q_div(Q(25, 16) - w0, two * w0) + Q(4, 75),
        10 ** 12,
    )
    c16_hi = v1_round_up(c8_hi - lnpi_lo + c_psi0_hi, 10 ** 12)

    alpha0_b_lo = Q(4, 1) * v1_log_iv(v1_q_div(x0_b, two))[0]
    alpha0_b_hi = Q(4, 1) * v1_log_iv(v1_q_div(x0_b, two))[1]
    alpha0_r_lo = Q(4, 1) * v1_log_iv(v1_q_div(x0_r, two))[0]
    alpha0_r_hi = Q(4, 1) * v1_log_iv(v1_q_div(x0_r, two))[1]
    ln_x1b_hi = v1_log_iv(v1_q_div(x1_b, two))[1]
    ln_x1r_hi = v1_log_iv(v1_q_div(x1_r, two))[1]

    q_shift_b = v1_round_dn(two + v1_q_div(c, two) - two * lnt_hi - c16_hi - two * ln_x1b_hi, 10 ** 12)
    q_shift_r = v1_round_dn(two + v1_q_div(c, two) - two * lnt_hi - c16_hi - two * ln_x1r_hi, 10 ** 12)
    v1_require(q_shift_b > 0 and Q(1, 2) - v1_q_div(q_shift_b, U) > 0, "Q_b positivity failed")
    v1_require(q_shift_r > 0 and Q(1, 2) - v1_q_div(q_shift_r, U + h) > 0, "Q_r positivity failed")

    # Build exact 1D log-concave moment table Mhat[(f, g)][r] for f, g in {W, U, S, T}
    if lam == one:
        basis = {
            "W": [(0, one, one)],
            "U": [(1, one, one)],
            "S": [(2, one, one)],
            "T": [],
        }
        maj = {
            "W": (one, 0, one),
            "U": (one, 1, one),
            "S": (one, 2, one),
            "T": (Q(0, 1), 2, one),
        }
    else:
        c2 = v1_q_div(-one, lam - one)
        basis = {
            "W": [(0, c1, one), (0, c2, lam)],
            "U": [(1, c1, one), (1, -c1, lam)],
            "S": [(2, c1, one)],
            "T": [(2, c1 * lam, lam)],
        }
        maj = {
            "W": (c1, 0, one),
            "U": (c1, 1, one),
            "S": (c1, 2, one),
            "T": (c1 * lam, 2, lam),
        }

    disc_fac = v1_q_div(J0, D * z0_lo)
    Mhat: dict[tuple[str, str], list[Q]] = {}
    for f in ("W", "U", "S", "T"):
        for g in ("W", "U", "S", "T"):
            arr: list[Q] = []
            a1, d1, r1 = maj[f]
            a2, d2, r2 = maj[g]
            for r in range(7):
                integ = Q(0, 1)
                for df, cf, lf in basis[f]:
                    for dg, cg, lg in basis[g]:
                        p = r + df + dg
                        integ = integ + v1_q_div(cf * cg * Q(v1_fact(p), 1), (lf + lg) ** (p + 1))
                p_tot = r + d1 + d2
                R_tot = r1 + r2
                if a1 == 0 or a2 == 0:
                    pk = Q(0, 1)
                elif p_tot == 0:
                    pk = one if (f == "W" and g == "W") else (a1 * a2)
                else:
                    pk = a1 * a2 * v1_q_div(Q(v1_fact(p_tot), 1), R_tot ** p_tot)
                arr.append(v1_round_up(integ + disc_fac * pk, 10 ** 14))
            Mhat[(f, g)] = arr

    def sum2d_poly_x(
        poly_x: dict[int, Q],
        terms_a: list[tuple[Q, str, str]],
        terms_b: list[tuple[Q, str, str]],
    ) -> Q:
        tot = Q(0, 1)
        for deg_k, ck in poly_x.items():
            if ck == 0:
                continue
            v1_require(ck >= 0, f"negative x^{deg_k} coefficient in sum2d_poly_x")
            sub = Q(0, 1)
            for cA, fA, gA in terms_a:
                v1_require(cA >= 0, "negative coefficient in terms_a")
                for cB, fB, gB in terms_b:
                    v1_require(cB >= 0, "negative coefficient in terms_b")
                    m1 = Mhat[(fA, fB)]
                    m2 = Mhat[(gA, gB)]
                    sb = Q(0, 1)
                    for r in range(deg_k + 1):
                        sb = sb + Q(v1_comb(deg_k, r), 1) * m1[r] * m2[deg_k - r]
                    sub = sub + cA * cB * sb
            tot = tot + ck * sub
        return tot

    def collapse_y(p_xy: V1Poly) -> dict[int, Q]:
        out: dict[int, Q] = {}
        for (ix, jy), val in p_xy.items():
            v1_require(jy != 1, "non-integrable y^1 term")
            sc = one if jy == 0 else v1_q_div(one, Q(jy - 1, 1) * (U ** (jy - 1)))
            out[ix] = out.get(ix, Q(0, 1)) + val * sc
        return out

    xp = V1Poly({(1, 0): one})
    yp = V1Poly({(0, 1): one})

    # Verify bulk P monotonicity & nonnegativity
    v1_require(one + v1_q_div(alpha0_b_lo - Q(12, 1), U) > 0, "P x^2 nonnegativity failed")
    v1_require(one + v1_q_div(alpha0_b_lo - Q(8, 1), U) > 0, "P monotonicity in alpha0 failed")
    A0_b = one + alpha0_b_hi * yp
    P = (xp ** 2) * (A0_b ** 2) * (one + (alpha0_b_hi - Q(12, 1)) * yp + v1_q_div(Q(12, 1), x0_b) * xp * yp)
    G_poly = Q(1, 2) + (v1_q_div(two, x1_b) * xp - q_shift_b) * yp
    PGy2 = (yp ** 2) * P * G_poly

    a0U_b = one + v1_q_div(alpha0_b_hi, U)
    xpB = xp + B0
    xpB2 = xpB ** 2
    Pd = (
        (xpB2 - (xp ** 2)) * ((a0U_b ** 3) + v1_q_div(Q(12, 1), x0_b) * (a0U_b ** 2) * xp.scale_div(U))
        + xpB2 * v1_q_div(Q(12, 1) * (a0U_b ** 2) * B0, x0_b * U)
    )

    a0U_r = one + v1_q_div(alpha0_r_hi, U)
    a0Uh_r = one + v1_q_div(alpha0_r_lo, U + h)
    c_pr = (a0U_r ** 3) + v1_q_div(Q(12, 1) * (a0Uh_r ** 2) * (B0 - x0_r), x0_r * (U + h))
    v1_require(c_pr > 0, "Pr constant term nonpositive")
    Pr = xpB2 * (c_pr + v1_q_div(Q(12, 1), x0_r) * (a0U_r ** 2) * xp.scale_div(U))
    Pmax = xpB2 * ((a0U_r ** 3) + v1_q_div(Q(12, 1), x0_r) * (a0U_r ** 2) * xp.scale_div(U))
    Gr = Q(1, 2) - v1_q_div(q_shift_r, U + h) + v1_q_div(two, x1_r) * xp.scale_div(U)

    # Check pointwise nonnegativity of every x-coefficient on y in (0, 1/U]
    ah_m3y = ah - (Q(3, 1) * alpha_rho) * yp
    v1_check_poly_nonneg_in_x(P, v1_q_div(one, U), "P")
    v1_check_poly_nonneg_in_x(G_poly, v1_q_div(one, U), "G_poly")
    v1_check_poly_nonneg_in_x(ah_m3y, v1_q_div(one, U), "ah_m3y")
    v1_check_poly_nonneg_in_x(Pd, v1_q_div(one, U), "Pd")
    v1_check_poly_nonneg_in_x(Pr, v1_q_div(one, U), "Pr")
    v1_check_poly_nonneg_in_x(Gr, v1_q_div(one, U), "Gr")
    v1_check_poly_nonneg_in_x(Pmax, v1_q_div(one, U), "Pmax")

    # Since P, G_poly, and ah_m3y each have nonnegative x-coefficients pointwise on (0, 1/U],
    # their products PGy2, PGy2*ah_m3y, and PGy2*ah_m3y^2 automatically have nonnegative
    # x-coefficients pointwise on (0, 1/U] (and their y-integrals are also checked >= 0 below).
    P_ww = PGy2 * (ah_m3y ** 2)
    P_wu = PGy2 * ah_m3y

    fac = D * D * (t ** 4) * ((one + eps) ** 2)
    t_WW = [(one, "W", "W")]
    t_UW = [(one, "U", "W"), (one, "W", "U")]

    # J1 (bulk)
    bulk = fac * (
        sum2d_poly_x(collapse_y(P_ww), t_WW, t_WW)
        + Q(1, 2) * sum2d_poly_x(collapse_y(P_wu), t_WW, t_UW)
        + Q(1, 16) * sum2d_poly_x(collapse_y(PGy2), t_UW, t_UW)
    )

    # J2 (shift)
    PdG = Pd * (Q(1, 2) + v1_q_div(two, x1_b) * xp.scale_div(U))
    t_H0 = [(ah, "W", "W"), (Q(1, 4), "U", "W"), (Q(1, 4), "W", "U")]
    shift = fac * v1_q_div(Q(4, 1), U * U) * sum2d_poly_x(collapse_y(PdG), t_H0, t_H0)

    # J3 (ramp)
    r_shift = max(Q(0, 1), ah - v1_q_div(Q(3, 1) * alpha_rho, U + h))
    t_Hramp = [(v1_q_div(Q(6, 5), h) + r_shift, "W", "W"), (Q(1, 4), "U", "W"), (Q(1, 4), "W", "U")]
    ramp = fac * v1_q_div(one, U * U) * sum2d_poly_x(collapse_y(Pr * Gr), t_WW, t_Hramp)

    # J4 (archimedean)
    Pmax_x = collapse_y(Pmax)
    rp_c = max(v1_q_abs(a - one), v1_q_abs(a - one + two * rho_min))
    t_Rp = [(rp_c, "W", "W"), (Q(1, 2), "U", "W"), (Q(1, 2), "W", "U")]
    j0 = max(
        v1_q_abs(-Q(1, 2) * ah) + rho_prime_max,
        v1_q_abs((-Q(1, 2) + rho_min) * (ah + rho_min)) + rho_prime_max,
    )
    j1 = v1_q_div(
        max(v1_q_abs(Q(4, 1) * a - Q(5, 1)), v1_q_abs(Q(4, 1) * a - Q(5, 1) + Q(8, 1) * rho_min)),
        Q(16, 1),
    )
    t_Jmaj = [
        (j0, "W", "W"),
        (j1, "U", "W"),
        (j1, "W", "U"),
        (Q(1, 8), "U", "U"),
        (Q(1, 16), "S", "W"),
        (Q(1, 16), "T", "W"),
        (Q(1, 16), "W", "S"),
        (Q(1, 16), "W", "T"),
    ]
    arch = fac * c_gamma * (
        v1_q_div(Q(24, 1), (h ** 3) * (U ** 3)) * sum2d_poly_x(Pmax_x, t_WW, t_WW)
        + Q(4, 1) * v1_q_div(Q(6, 5), h * (U ** 3)) * sum2d_poly_x(Pmax_x, t_Rp, t_Rp)
        + v1_q_div(two, U * U) * sum2d_poly_x(Pmax_x, t_Jmaj, t_Jmaj)
    )

    # J5 (prime terms): uses W_lam(x) <= c1*e^(-x) and U_lam(x) <= x*W_lam(x)
    b0_hi = v1_gamma_one_third_hi()
    s43_hi = v1_zeta_210_hi(4, 3, N_sum=N_zeta)

    def prime_moment(p_xy: V1Poly) -> Q:
        def b_fn(i: int) -> Q:
            val = b0_hi
            if i:
                for k_i in range(i + 1):
                    val = val * (Q(k_i, 1) + Q(1, 3))
            return val

        def m_fn(j: int) -> Q:
            acc = Q(0, 1)
            for i in range(j + 1):
                acc = acc + Q(v1_comb(j, i), 1) * b_fn(i) * b_fn(j - i)
            return acc

        return sum((coef * m_fn(i) for (i, _), coef in p_xy.items()), Q(0, 1))

    v1_require(Q(0, 1) < ah < Q(1, 4), "ah out of (0, 1/4)")
    hm_c = v1_round_up(c1 * c1 * v1_q_div(v1_exp_iv(Q(4, 1) * ah - one)[1], Q(4, 1)), 10 ** 12)
    c22 = Q(1, 2) + v1_q_div(Q(7, 10), U)
    prime_c = Q(4, 1) * c22 * hm_c * c1 * c1
    z0_m43 = v1_pow_rat_iv(z0_lo, -4, 3, scale=10 ** 12)[1]
    H_poly = ah + xp.scale_div(Q(4, 1))
    arith = (
        v1_q_div(prime_c * ((one + eps) ** 2) * (t ** 4) * s43_hi * z0_m43, U)
        * prime_moment(Pmax * (one + Q(3, 1) * H_poly))
    )

    # J6 (conductor-1 pole term): W_lam^2 <= 1 in first integral, W_lam^2 <= c1^2*e^(-2x) in second
    c_pole_sum = sum((coef * c1 * c1 * Q(v1_fact(i), 1) for i, coef in Pmax_x.items()), Q(0, 1))
    C_pole = (Q(1, 2) + v1_q_div(one, z0_lo)) * c_pole_sum
    triv_c = v1_q_div(a * a - Q(1, 4), Q(4, 1))
    triv = v1_q_div(triv_c * ((one + eps) ** 2) * (t ** 4) * Q(4, 1) * C_pole, U * U * z0_lo)

    second = bulk + shift + ramp + arch + arith + triv
    rad = ((Q(8, 1) * delta * F0) ** 2) * first * second
    sq_scale = 10 ** 16
    rad_scaled_ceil = (rad.numerator * (sq_scale * sq_scale) + rad.denominator - 1) // rad.denominator
    zeros = Q(v1_isqrt_ceil(rad_scaled_ceil), sq_scale)
    v1_require(zeros * zeros >= rad, "isqrt_ceil soundness check failed")

    upper = B_rem + pole + zeros
    v1_require(
        upper < target_ub,
        f"upper bound {v1_fmt_ceil(upper, 10)} >= target {v1_fmt_floor(target_ub, 10)}",
    )

    return {
        "verifier": "V1_exact_fraction",
        "mode": "positive_control_v2" if use_positive_control else "record_hypo2_lam5",
        "lambda": str(lam),
        "A_lo": v1_fmt_floor(A_lo, 12),
        "A_hi": v1_fmt_ceil(A_hi, 12),
        "I1_lo": v1_fmt_floor(I1_lo, 12),
        "I1_hi": v1_fmt_ceil(I1_hi, 12),
        "I2_lo": v1_fmt_floor(I2_lo, 12),
        "I2_hi": v1_fmt_ceil(I2_hi, 12),
        "eta0": v1_fmt_floor(eta0, 12),
        "dI0": v1_fmt_floor(dI0, 12),
        "c": str(c),
        "U": v1_fmt_floor(U, 10),
        "z0_lo": v1_fmt_floor(z0_lo, 6),
        "C_half_1": v1_fmt_ceil(C_half_1, 8),
        "C_half_2": v1_fmt_ceil(C_half_2, 8),
        "I_B_1": v1_fmt_ceil(ws1["I_B"], 8),
        "I_B_2": v1_fmt_ceil(ws2["I_B"], 8),
        "eps": v1_fmt_ceil(eps, 10),
        "B_rem": v1_fmt_ceil(B_rem, 12),
        "pole_P0": v1_fmt_ceil(pole, 12),
        "first_A": v1_fmt_ceil(first, 14),
        "second_B": v1_fmt_ceil(second, 14),
        "J1_bulk": v1_fmt_ceil(bulk, 14),
        "J2_shift": v1_fmt_ceil(shift, 14),
        "J3_ramp": v1_fmt_ceil(ramp, 14),
        "J4_arch": v1_fmt_ceil(arch, 14),
        "J5_arith": v1_fmt_ceil(arith, 14),
        "J6_triv": v1_fmt_ceil(triv, 14),
        "zeros": v1_fmt_ceil(zeros, 12),
        "upper_bound_ceil_12d": v1_fmt_ceil(upper, 12),
        "target_upper_bound": f"{target_ub.numerator}/{target_ub.denominator}",
        "margin_floor_10d": v1_fmt_floor(target_ub - upper, 10),
    }


def main() -> int:
    t0 = time.monotonic()
    here = pathlib.Path(__file__).resolve().parent
    cert_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else here.joinpath("c81a_certificate.json")
    cert = v1_load_json_strict(cert_path)
    res_rec = v1_verify_certificate(cert, use_positive_control=False)
    res_pc = v1_verify_certificate(cert, use_positive_control=True)
    elapsed_ms = int((time.monotonic() - t0) * 1000)
    out = {
        "status": "PASS",
        "elapsed_ms": elapsed_ms,
        "record": res_rec,
        "positive_control_v2": res_pc,
    }
    print(json.dumps(out, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
