#!/usr/bin/env python3
"""
Verifier V2 (Independent Pure-Integer 128-bit Binary Fixed-Point Interval Arithmetic)
for Brun's constant upper bound C_81a < 2075815 / 1000000 = 2.075815.

Strictly independent from V1:
  - NO fractions import (100% pure Python int at binary scale 2^128)
  - Independent transcendental algorithms:
      * ln(x) via 4x repeated square-root reduction (x^(1/16) - 1) + alternating log(1+u)
      * exp(x) via binary scaling by 2^6 + direct integer Taylor summation
      * pi via Stormer formula: 24*atan(1/8) + 8*atan(1/57) + 4*atan(1/239)
  - Zero shared helper function or class names outside main() vs V1
  - Zero float literals, zero ast.Div ('/'), zero assert statements
  - Runnable under `python3 -B -O -I -S`
"""
from __future__ import annotations

import json
import pathlib
import sys
import time

FX_BITS = 128
FX_ONE = 1 << FX_BITS
FX_TWO = 2 << FX_BITS


def fx_check(ok: bool, detail: str) -> None:
    if not ok:
        raise ValueError(detail)


def fx_floor_shift(val: int, bits: int) -> int:
    return val >> bits


def fx_ceil_shift(val: int, bits: int) -> int:
    return -((-val) >> bits)


def fx_floor_div(num: int, den: int) -> int:
    fx_check(den > 0, "fx_floor_div requires den > 0")
    return num // den


def fx_ceil_div(num: int, den: int) -> int:
    fx_check(den > 0, "fx_ceil_div requires den > 0")
    return -((-num) // den)


def fx_from_int(n: int) -> tuple[int, int]:
    v = n << FX_BITS
    return v, v


def fx_from_rat(num: int, den: int) -> tuple[int, int]:
    fx_check(den > 0, "fx_from_rat requires den > 0")
    scaled = num << FX_BITS
    return fx_floor_div(scaled, den), fx_ceil_div(scaled, den)


def fx_add(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return a[0] + b[0], a[1] + b[1]


def fx_sub(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return a[0] - b[1], a[1] - b[0]


def fx_neg(a: tuple[int, int]) -> tuple[int, int]:
    return -a[1], -a[0]


def fx_abs(a: tuple[int, int]) -> tuple[int, int]:
    if a[0] >= 0:
        return a
    if a[1] <= 0:
        return -a[1], -a[0]
    hi = -a[0] if -a[0] > a[1] else a[1]
    return 0, hi


def fx_mul(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    p1 = a[0] * b[0]
    p2 = a[0] * b[1]
    p3 = a[1] * b[0]
    p4 = a[1] * b[1]
    lo = min(p1, p2, p3, p4)
    hi = max(p1, p2, p3, p4)
    return fx_floor_shift(lo, FX_BITS), fx_ceil_shift(hi, FX_BITS)


def fx_scale_int(a: tuple[int, int], k: int) -> tuple[int, int]:
    if k >= 0:
        return a[0] * k, a[1] * k
    return a[1] * k, a[0] * k


def fx_div_int(a: tuple[int, int], k: int) -> tuple[int, int]:
    fx_check(k > 0, "fx_div_int requires k > 0")
    return fx_floor_div(a[0], k), fx_ceil_div(a[1], k)


def fx_inv(b: tuple[int, int]) -> tuple[int, int]:
    if b[0] > 0:
        num = 1 << (2 * FX_BITS)
        return fx_floor_div(num, b[1]), fx_ceil_div(num, b[0])
    if b[1] < 0:
        inv_pos = fx_inv((-b[1], -b[0]))
        return fx_neg(inv_pos)
    raise ValueError("interval inversion across zero")


def fx_div(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return fx_mul(a, fx_inv(b))


def fx_pow_int(a: tuple[int, int], n: int) -> tuple[int, int]:
    fx_check(n >= 0, "fx_pow_int requires n >= 0")
    if n == 0:
        return FX_ONE, FX_ONE
    if n == 1:
        return a
    acc = (FX_ONE, FX_ONE)
    base = a
    e = n
    while e > 0:
        if e & 1:
            acc = fx_mul(acc, base)
        e >>= 1
        if e > 0:
            base = fx_mul(base, base)
    return acc


def fx_int_root_floor(n: int, k: int) -> int:
    fx_check(n >= 0 and k >= 1, "fx_int_root_floor domain error")
    if n < 2 or k == 1:
        return n
    if k == 2:
        x = 1 << ((n.bit_length() + 1) >> 1)
        while True:
            y = (x + n // x) >> 1
            if y >= x:
                return x
            x = y
    lo = 1
    hi = 1 << ((n.bit_length() + k - 1) // k)
    while lo < hi:
        mid = (lo + hi + 1) >> 1
        if mid ** k <= n:
            lo = mid
        else:
            hi = mid - 1
    return lo


def fx_int_root_ceil(n: int, k: int) -> int:
    r = fx_int_root_floor(n, k)
    return r if r ** k == n else r + 1


def fx_root(a: tuple[int, int], k: int) -> tuple[int, int]:
    fx_check(a[0] > 0 and k >= 1, "fx_root requires positive interval")
    if k == 1:
        return a
    shift = FX_BITS * (k - 1)
    lo = fx_int_root_floor(a[0] << shift, k)
    hi = fx_int_root_ceil(a[1] << shift, k)
    return lo, hi


def fx_pow_rat(a: tuple[int, int], p: int, q: int) -> tuple[int, int]:
    fx_check(a[0] > 0 and q >= 1, "fx_pow_rat domain error")
    if p == 0:
        return FX_ONE, FX_ONE
    if p < 0:
        return fx_inv(fx_pow_rat(a, -p, q))
    return fx_root(fx_pow_int(a, p), q)


def fx_fmt_floor(val: int, digits: int) -> str:
    if val < 0:
        return "-" + fx_fmt_ceil(-val, digits)
    p10 = 10 ** digits
    scaled = (val * p10) >> FX_BITS
    return f"{scaled // p10}.{scaled % p10:0{digits}d}"


def fx_fmt_ceil(val: int, digits: int) -> str:
    if val < 0:
        return "-" + fx_fmt_floor(-val, digits)
    p10 = 10 ** digits
    scaled = (val * p10 + FX_ONE - 1) >> FX_BITS
    return f"{scaled // p10}.{scaled % p10:0{digits}d}"


def fx_gcd(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return a


def fx_factorial(n: int) -> int:
    acc = 1
    for i in range(2, n + 1):
        acc *= i
    return acc


def fx_binom(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    k = min(k, n - k)
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= n - k + i
        den *= i
    return num // den


def fx_ln_point(x_int: int) -> tuple[int, int]:
    """Enclosure of ln(x_int / 2^128) via 4x sqrt reduction + alternating ln(1 + u)."""
    fx_check(x_int > 0, "fx_ln_point requires x > 0")
    k = 0
    m = x_int
    while m >= FX_TWO:
        m >>= 1
        k += 1
    while m < FX_ONE:
        m <<= 1
        k -= 1
    # Note: shifting right loses low bits; handle exactness by tracking interval [ml, mh]
    ml = x_int
    mh = x_int
    if k > 0:
        ml = x_int >> k
        mh = -((-x_int) >> k)
    elif k < 0:
        ml = x_int << (-k)
        mh = x_int << (-k)

    def ln_unit_iv(iv: tuple[int, int]) -> tuple[int, int]:
        # Take 4 square roots: r = iv^(1/16) in [1, 2^(1/16) < 1.045]
        r = iv
        for _ in range(4):
            r = fx_root(r, 2)
        u = (r[0] - FX_ONE, r[1] - FX_ONE)
        fx_check(u[0] >= 0 and u[1] < (FX_ONE >> 4), "ln_unit_iv u out of [0, 1/16)")
        # Alternating Taylor series: ln(1 + u) = sum_{j=1}^{2N} (-1)^(j-1) u^j / j
        # Since 0 <= u < 1/16, alternating error after even 2N = 30 terms is <= u^31 / 31 < 2^(-128)!
        # Evaluate at u[0] for lower bound and u[1] for upper bound (ln(1+u) strictly increasing)
        def eval_alt(ub: int, is_hi: bool) -> int:
            if ub == 0:
                return 0
            # Sum pairs (u^(2m-1)/(2m-1) - u^(2m)/(2m)) >= 0
            u_iv = (ub, ub)
            up = u_iv
            acc = (0, 0)
            for j in range(1, 31):
                term = fx_div_int(up, j)
                if j % 2 == 1:
                    acc = fx_add(acc, term)
                else:
                    acc = fx_sub(acc, term)
                up = fx_mul(up, u_iv)
            # Remainder after j=30 (last term was negative) is in [0, u^31 / 31]
            rem_hi = fx_div_int(up, 31)[1]
            return acc[1] + rem_hi if is_hi else acc[0]

        lo_16 = eval_alt(u[0], False)
        hi_16 = eval_alt(u[1], True)
        return lo_16 << 4, hi_16 << 4

    lm = ln_unit_iv((ml, mh))
    if k == 0:
        return lm
    l2 = ln_unit_iv((FX_TWO, FX_TWO))
    return fx_add(lm, fx_scale_int(l2, k))


def fx_ln(a: tuple[int, int]) -> tuple[int, int]:
    fx_check(a[0] > 0, "fx_ln requires positive interval")
    lo = fx_ln_point(a[0])[0]
    hi = fx_ln_point(a[1])[1]
    return lo, hi


def fx_exp_point(x_int: int) -> tuple[int, int]:
    """Enclosure of exp(x_int / 2^128) via binary scaling by 2^s and Taylor series."""
    if x_int == 0:
        return FX_ONE, FX_ONE
    if x_int < 0:
        pos = fx_exp_point(-x_int)
        return fx_inv(pos)
    s = 6
    while (x_int >> s) > (FX_ONE >> 3):
        s += 1
    yl = x_int >> s
    yh = -((-x_int) >> s)
    # Since 0 <= y <= 1/8, 28 terms gives remainder < (1/8)^29 / 29! << 2^(-150)
    def eval_exp_small(yb: int, is_hi: bool) -> int:
        y_iv = (yb, yb)
        acc = (FX_ONE, FX_ONE)
        tp = (FX_ONE, FX_ONE)
        for j in range(1, 29):
            tp = fx_div_int(fx_mul(tp, y_iv), j)
            acc = fx_add(acc, tp)
        nxt = fx_div_int(fx_mul(tp, y_iv), 29)
        if is_hi:
            return acc[1] + (nxt[1] << 1)
        return acc[0]

    iv = (eval_exp_small(yl, False), eval_exp_small(yh, True))
    for _ in range(s):
        iv = fx_mul(iv, iv)
    return iv


def fx_exp(a: tuple[int, int]) -> tuple[int, int]:
    lo = fx_exp_point(a[0])[0]
    hi = fx_exp_point(a[1])[1]
    return lo, hi


def fx_pi() -> tuple[int, int]:
    """Stormer formula: pi = 24*atan(1/8) + 8*atan(1/57) + 4*atan(1/239)."""
    def atan_recip(m: int, pairs: int) -> tuple[int, int]:
        m2 = m * m
        acc = (0, 0)
        pm = m
        for j in range(2 * pairs):
            term = fx_from_rat(1, (2 * j + 1) * pm)
            if j % 2 == 0:
                acc = fx_add(acc, term)
            else:
                acc = fx_sub(acc, term)
            pm *= m2
        rem = fx_from_rat(1, (4 * pairs + 1) * pm)
        # Last term was negative (j = 2*pairs - 1), so true value is in [acc[0], acc[1] + rem[1]]
        return acc[0], acc[1] + rem[1]

    t1 = fx_scale_int(atan_recip(8, 24), 24)
    t2 = fx_scale_int(atan_recip(57, 13), 8)
    t3 = fx_scale_int(atan_recip(239, 10), 4)
    return fx_add(fx_add(t1, t2), t3)


def fx_load_json_strict(path: pathlib.Path) -> dict:
    def no_float(s: str) -> None:
        raise ValueError(f"float literal forbidden in JSON: {s}")

    def no_const(s: str) -> None:
        raise ValueError(f"non-finite JSON constant forbidden: {s}")

    def no_dups(pairs: list[tuple[str, object]]) -> dict:
        out: dict = {}
        for k, v in pairs:
            if k in out:
                raise ValueError(f"duplicate JSON key: {k}")
            out[k] = v
        return out

    raw = path.read_text(encoding="utf-8")
    obj = json.loads(raw, parse_float=no_float, parse_constant=no_const, object_pairs_hook=no_dups)
    fx_check(isinstance(obj, dict), "JSON root must be object")
    return obj


def fx_parse_rat_pair(pair: object, label: str) -> tuple[int, int]:
    fx_check(isinstance(pair, list) and len(pair) == 2, f"{label} must be [num, den]")
    num, den = pair[0], pair[1]
    fx_check(type(num) is int and type(den) is int and den > 0, f"{label} must be [int, pos_int]")
    return num, den


def fx_e2_iv(s: tuple[int, int], cache: dict[tuple[int, int], tuple[int, int]]) -> tuple[int, int]:
    if s in cache:
        return cache[s]
    fx_check(s[0] > 0, "fx_e2_iv requires s > 0")
    thr_lo = fx_from_rat(1, 100)[0]
    thr_hi = fx_from_int(40)[0]
    if s[1] <= thr_lo:
        hi = fx_div_int(fx_mul(s, s), 24)[1]
        res = (0, hi)
    elif s[0] >= thr_hi:
        half_s = fx_div_int(s, 2)
        ln_iv = fx_ln(half_s)
        eps_tail = fx_from_rat(1, 10 ** 15)[1]
        res = fx_div_int((ln_iv[0], ln_iv[1] + eps_tail), 2)
    else:
        es = fx_exp(s)
        one = (FX_ONE, FX_ONE)
        coth = fx_add(one, fx_div((FX_TWO, FX_TWO), fx_sub(es, one)))
        arg = fx_mul(fx_div_int(s, 2), coth)
        res = fx_div_int(fx_ln(arg), 2)
    cache[s] = res
    return res


def fx_mod210_bounds() -> tuple[tuple[int, int], tuple[int, int]]:
    # Exact scaled-by-35 arithmetic on integers: D = 8/35
    cnt = 0
    min_35 = 0
    max_35 = 0
    for r in range(1, 211):
        eb = 35 * cnt - 8 * r
        if eb < min_35:
            min_35 = eb
        if eb > max_35:
            max_35 = eb
        if fx_gcd(r, 210) == 1:
            cnt += 1
        ea = 35 * cnt - 8 * r
        if ea < min_35:
            min_35 = ea
        if ea > max_35:
            max_35 = ea
    fx_check(cnt == 48, "phi(210) != 48")
    b_num = max(-min_35, max_35)
    j_num = max_35 - min_35
    fx_check(b_num == 53 and j_num == 106, "mod-210 discrepancy mismatch")
    return fx_from_rat(53, 35), fx_from_rat(106, 35)


def fx_gamma_third_hi() -> int:
    T = fx_from_int(6)
    t13 = fx_root(T, 3)
    s_acc = (0, 0)
    tp = (FX_ONE, FX_ONE)
    fact = 1
    for k in range(31):
        if k > 0:
            tp = fx_mul(tp, T)
            fact *= k
        den_iv = fx_from_rat(fact * (3 * k + 1), 3)
        coef = fx_div(tp, den_iv)
        term = fx_mul(coef, t13)
        if k % 2 == 0:
            s_acc = fx_add(s_acc, term)
        else:
            s_acc = fx_sub(s_acc, term)
    em6 = fx_exp(fx_from_int(-6))
    tail = fx_div(em6, fx_mul(t13, t13))
    return fx_add(s_acc, tail)[1]


def fx_zeta210_hi(p_num: int, p_den: int, N_sum: int) -> int:
    fx_check(p_num > p_den and p_den > 0, "fx_zeta210_hi requires s > 1")
    acc_hi = 0
    for n in range(1, N_sum + 1):
        acc_hi += fx_pow_rat(fx_from_int(n), -p_num, p_den)[1]
    n_half = fx_from_rat(2 * N_sum + 1, 2)
    sig_m1 = fx_from_rat(p_num - p_den, p_den)
    tail = fx_div(fx_pow_rat(n_half, p_den - p_num, p_den), sig_m1)
    z_hi = acc_hi + tail[1]
    prod = (FX_ONE, FX_ONE)
    one = (FX_ONE, FX_ONE)
    for pr in (2, 3, 5, 7):
        pr_neg = fx_pow_rat(fx_from_int(pr), -p_num, p_den)
        prod = fx_mul(prod, fx_sub(one, pr_neg))
    return fx_mul((0, z_hi), prod)[1]


def fx_sieve_primes(lo: int, hi: int) -> list[int]:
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


def fx_e0_box(al: tuple[int, int], ar: tuple[int, int], A_iv: tuple[int, int], cache: dict) -> tuple[int, int]:
    one = (FX_ONE, FX_ONE)
    D = fx_from_rat(8, 35)
    div105 = ((1, 1), (3, -1), (5, -1), (7, -1), (15, 1), (21, 1), (35, 1), (105, -1))
    qb = fx_scale_int(fx_mul(ar, ar), 5)[1]
    lo = -qb
    hi = qb

    four = fx_from_int(4)[0]
    if ar[1] <= four:
        l1 = 0
        h1 = 0
        for j, mu in div105:
            jl = fx_e2_iv(fx_scale_int(al, j), cache)
            jr = fx_e2_iv(fx_scale_int(ar, j), cache)
            if mu > 0:
                l1 += fx_div_int(jl, j)[0]
                h1 += fx_div_int(jr, j)[1]
            else:
                l1 -= fx_div_int(jr, j)[1]
                h1 -= fx_div_int(jl, j)[0]
        if l1 > lo:
            lo = l1
        if h1 < hi:
            hi = h1

    quarter = fx_from_rat(1, 4)[0]
    if al[0] >= quarter:
        eal_hi = fx_exp(fx_neg(al))[1]
        ear_lo = fx_exp(fx_neg(ar))[0]
        ln_al_lo = fx_ln(al)[0]
        ln_ar_hi = fx_ln(ar)[1]
        r_lo = ear_lo + fx_mul(D, (ln_al_lo - A_iv[1], ln_al_lo - A_iv[1]))[0]
        r_hi = eal_hi + fx_mul(D, (ln_ar_hi - A_iv[0], ln_ar_hi - A_iv[0]))[1]
        e11 = fx_exp(fx_scale_int(al, -11))
        e2 = fx_exp(fx_scale_int(al, -2))
        tail_hi = fx_div(e11, fx_scale_int(fx_sub(one, e2), 11))[1]
        if r_lo > lo:
            lo = r_lo
        if r_hi + tail_hi < hi:
            hi = r_hi + tail_hi

    fx_check(lo <= hi, "empty E_0 box in fx_e0_box")
    return lo, hi


def fx_certify_c_half(
    cs: list[tuple[int, int]],
    lams: list[tuple[int, int]],
    z_min: tuple[int, int],
    A_iv: tuple[int, int],
    I_iv: tuple[int, int],
    b_iv: tuple[int, int],
    J0_iv: tuple[int, int],
    e_iv: tuple[int, int],
    t0_pair: tuple[int, int],
    tend_pair: tuple[int, int],
    step_num: int,
    step_den: int,
    P_split: int,
    N_zeta: int,
    P0_euler: int,
) -> dict[str, int]:
    one = (FX_ONE, FX_ONE)
    two = (FX_TWO, FX_TWO)
    D = fx_from_rat(8, 35)

    # Exact rational sum check on cs (pairs of (num, den))
    # cs and lams are passed as exact (num, den) rational pairs!
    s_num = 0
    s_den = 1
    for cn, cd in cs:
        s_num = s_num * cd + cn * s_den
        s_den = s_den * cd
    fx_check(s_num == s_den, "sum(cs) != 1")
    for ln, ld in lams:
        fx_check(ln >= ld and ld > 0, "all lam_j must be >= 1")

    cs_fx = [fx_from_rat(cn, cd) for cn, cd in cs]
    lams_fx = [fx_from_rat(ln, ld) for ln, ld in lams]

    # c_quad = 5 * sum |c_j| * lam_j^2
    c_quad_hi = 0
    for c_iv, l_iv in zip(cs_fx, lams_fx):
        c_quad_hi += fx_mul(fx_abs(c_iv), fx_mul(l_iv, l_iv))[1]
    c_quad_iv = (0, 5 * c_quad_hi)

    # Build exact rational t-grid in 10^4 units (identical knot positions as V1!)
    t_grid_num: list[int] = [t0_pair[0] * (10000 // t0_pair[1])]
    fx_check(10000 % t0_pair[1] == 0, "t0 denominator must divide 10000")
    tend_10k = tend_pair[0] * (10000 // tend_pair[1])
    fx_check(10000 % tend_pair[1] == 0, "t_end denominator must divide 10000")
    while True:
        nxt = (t_grid_num[-1] * step_num + step_den - 1) // step_den
        if nxt >= tend_10k:
            t_grid_num.append(tend_10k)
            break
        t_grid_num.append(nxt)

    tend_fx = fx_from_rat(tend_pair[0], tend_pair[1])
    ln_tend = fx_ln(tend_fx)
    A_eff = fx_add(A_iv, I_iv)
    fx_check(2 * ln_tend[0] > FX_ONE + A_eff[1], "tail monotonicity 2*ln(t_end) > 1 + A + I_W failed")

    tend_sq = fx_mul(tend_fx, tend_fx)
    tail_eps_hi = 0
    for c_iv, l_iv in zip(cs_fx, lams_fx):
        u_min = fx_mul(l_iv, tend_sq)
        eu = fx_exp(fx_neg(u_min))
        e11 = fx_exp(fx_scale_int(u_min, -11))
        e2 = fx_exp(fx_scale_int(u_min, -2))
        tj_hi = eu[1] + fx_div(e11, fx_scale_int(fx_sub(one, e2), 11))[1]
        tail_eps_hi += fx_mul(fx_abs(c_iv), (0, tj_hi))[1]
    tail_eps_iv = (0, tail_eps_hi)

    e2_cache: dict = {}
    Ms: list[int] = []
    F_raw: list[int] = []
    for i in range(len(t_grid_num) - 1):
        tl = fx_from_rat(t_grid_num[i], 10000)
        tr = fx_from_rat(t_grid_num[i + 1], 10000)
        al = fx_mul(tl, tl)
        ar = fx_mul(tr, tr)
        acc = (0, 0)
        for c_iv, l_iv in zip(cs_fx, lams_fx):
            box = fx_e0_box(fx_mul(l_iv, al), fx_mul(l_iv, ar), A_iv, e2_cache)
            acc = fx_add(acc, fx_mul(c_iv, box))
        m_i = fx_abs(acc)[1]
        q_cap = fx_mul(c_quad_iv, fx_mul(ar, ar))[1]
        if q_cap < m_i:
            m_i = q_cap
        Ms.append(m_i)
        F_raw.append(fx_div((0, m_i), al)[1])

    g_end_hi = fx_div(
        fx_add(fx_mul(D, fx_sub(fx_scale_int(ln_tend, 2), A_eff)), tail_eps_iv),
        tend_sq,
    )[1]

    i_pk = 0
    for i in range(1, len(F_raw)):
        if F_raw[i] > F_raw[i_pk]:
            i_pk = i
    F_uni = list(F_raw)
    t0_fx = fx_from_rat(t0_pair[0], t0_pair[1])
    t0_sq = fx_mul(t0_fx, t0_fx)
    f0_edge = fx_mul(c_quad_iv, t0_sq)[1]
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

    for i in range(len(F_uni)):
        fx_check(F_uni[i] >= F_raw[i], "F_uni majorization failure")
    for i in range(i_pk):
        fx_check(F_uni[i] <= F_uni[i + 1], "F_uni pre-peak failure")
    for i in range(i_pk, len(F_uni) - 1):
        fx_check(F_uni[i] >= F_uni[i + 1], "F_uni post-peak failure")
    fx_check(F_uni[0] >= f0_edge and F_uni[-1] >= g_end_hi, "F_uni boundary failure")

    I_0_hi = fx_div_int(fx_mul(c_quad_iv, fx_pow_int(t0_fx, 3)), 3)[1]
    I_mid_hi = 0
    for i in range(len(F_uni)):
        dt = fx_from_rat(t_grid_num[i + 1] - t_grid_num[i], 10000)
        I_mid_hi += fx_mul((0, F_uni[i]), dt)[1]
    I_tail_hi = fx_div(
        fx_add(fx_mul(D, fx_sub(fx_add(fx_scale_int(ln_tend, 2), two), A_eff)), tail_eps_iv),
        tend_fx,
    )[1]
    I_B_hi = I_0_hi + I_mid_hi + I_tail_hi
    V_plus_hi = F_uni[i_pk]

    C34_hi = fx_mul(c_quad_iv, fx_pow_rat(t0_sq, 5, 4))[1]
    C14_hi = fx_mul(c_quad_iv, fx_pow_rat(t0_sq, 7, 4))[1]
    for i in range(len(Ms)):
        tl = fx_from_rat(t_grid_num[i], 10000)
        tl_12 = fx_root(tl, 2)
        tl_32 = fx_mul(tl, tl_12)
        v34 = fx_div((0, Ms[i]), tl_32)[1]
        v14 = fx_div((0, Ms[i]), tl_12)[1]
        if v34 > C34_hi:
            C34_hi = v34
        if v14 > C14_hi:
            C14_hi = v14
    exp_34 = fx_exp(fx_mul(fx_from_rat(3, 4), A_eff))
    exp_14 = fx_exp(fx_mul(fx_from_rat(1, 4), A_eff))
    tend_12 = fx_root(tend_fx, 2)
    c34_t = fx_div(D, fx_mul(fx_from_rat(3, 4), fx_mul(e_iv, exp_34)))[1] + fx_div(tail_eps_iv, fx_mul(tend_fx, tend_12))[1]
    c14_t = fx_div(D, fx_mul(fx_from_rat(1, 4), fx_mul(e_iv, exp_14)))[1] + fx_div(tail_eps_iv, tend_12)[1]
    if c34_t > C34_hi:
        C34_hi = c34_t
    if c14_t > C14_hi:
        C14_hi = c14_t

    small_euler = fx_sieve_primes(11, P0_euler)

    def prod_hi(c_num: int, a_num: int, a_den: int) -> int:
        sig_num = a_num + a_den
        z210_hi = fx_zeta210_hi(sig_num, a_den, N_zeta)
        P_sig_hi = fx_ln((FX_ONE, z210_hi))[1]
        head_log_hi = 0
        head_p_lo = 0
        for pr in small_euler:
            pr_fx = fx_from_int(pr)
            pr_a = fx_pow_rat(pr_fx, a_num, a_den)
            term = fx_div(fx_from_int(c_num), fx_scale_int(pr_a, pr - 2))
            head_log_hi += fx_ln(fx_add(one, term))[1]
            head_p_lo += fx_pow_rat(pr_fx, -sig_num, a_den)[0]
        tail_p_hi = max(0, P_sig_hi - head_p_lo)
        log_tot_hi = head_log_hi + fx_mul(fx_from_rat(c_num * P0_euler, P0_euler - 2), (0, tail_p_hi))[1]
        return fx_exp((0, log_tot_hi))[1]

    Sl_34_hi = prod_hi(2, 1, 4)
    Sl_12_hi = prod_hi(2, 1, 2)
    Sd_1_hi = prod_hi(2, 1, 1)
    z32_hi = fx_zeta210_hi(3, 2, N_zeta)

    U_hi = fx_mul(J0_iv, (0, V_plus_hi))[1]
    W_hi = fx_mul((0, C14_hi), (0, z32_hi))[1]
    u2w_hi = fx_mul(fx_mul((U_hi, U_hi), (U_hi, U_hi)), (W_hi, W_hi))[1]
    K_err_hi = fx_root((u2w_hi, u2w_hi), 3)[1]

    split_primes = fx_sieve_primes(11, P_split) if P_split >= 11 else []
    sub_34_lo = 0
    sum_lin_small_hi = 0
    sum_rgt_small_hi = 0
    for pr in split_primes:
        pr_14 = fx_pow_rat(fx_from_int(pr), 1, 4)
        sub_34_lo += fx_div(two, fx_scale_int(pr_14, pr - 2))[0]
        sum_lin_small_hi += fx_from_rat(pr, pr - 2)[1]
        sum_rgt_small_hi += fx_from_rat(1, pr - 2)[1]

    z12 = fx_root(z_min, 2)
    z14 = fx_root(z_min, 4)
    z32 = fx_mul(z_min, z12)

    t_a1 = fx_div(c_quad_iv, fx_mul(z32, b_iv))[1]
    t_main = fx_div(fx_mul(D, fx_mul((0, I_B_hi), fx_mul((0, Sl_12_hi), (0, Sd_1_hi)))), b_iv)[1]
    t_r11 = fx_div((0, U_hi), fx_mul(z12, b_iv))[1]

    rem_lin_hi = max(0, Sl_34_hi - FX_ONE - sub_34_lo)
    prod_sl_hi = fx_mul((0, Sl_12_hi), (0, Sl_34_hi))[1]
    rem_rgt_hi = max(0, prod_sl_hi - FX_ONE - sub_34_lo)

    t_lin = (
        fx_div(fx_mul(two, fx_mul(c_quad_iv, (0, sum_lin_small_hi))), fx_mul(z32, b_iv))[1]
        + fx_div(fx_mul((0, C34_hi), (0, rem_lin_hi)), fx_mul(z14, b_iv))[1]
    )
    t_rgt = (
        fx_div(fx_mul(two, fx_mul((0, U_hi), (0, sum_rgt_small_hi))), fx_mul(z12, b_iv))[1]
        + fx_div(fx_mul((0, K_err_hi), (0, rem_rgt_hi)), fx_mul(z14, b_iv))[1]
    )
    return {
        "I_B_hi": I_B_hi,
        "V_plus_hi": V_plus_hi,
        "C_half_hi": t_a1 + t_lin + t_main + t_r11 + t_rgt,
    }


def fx_poly_add(p: dict, q: dict) -> dict:
    out = dict(p)
    for k, v in q.items():
        if k in out:
            out[k] = fx_add(out[k], v)
        else:
            out[k] = v
    return out


def fx_poly_sub(p: dict, q: dict) -> dict:
    out = dict(p)
    for k, v in q.items():
        nv = fx_neg(v)
        if k in out:
            out[k] = fx_add(out[k], nv)
        else:
            out[k] = nv
    return out


def fx_poly_mul(p: dict, q: dict) -> dict:
    out: dict = {}
    for (i, j), v in p.items():
        for (k, l), w in q.items():
            idx = (i + k, j + l)
            pr = fx_mul(v, w)
            if idx in out:
                out[idx] = fx_add(out[idx], pr)
            else:
                out[idx] = pr
    return out


def fx_poly_scale(p: dict, sc: tuple[int, int]) -> dict:
    return {k: fx_mul(v, sc) for k, v in p.items()}


def fx_check_poly_x_nonneg(p: dict, y_max: tuple[int, int], name: str) -> None:
    by_x: dict[int, list[tuple[int, tuple[int, int]]]] = {}
    for (i, j), iv in p.items():
        if iv != (0, 0):
            by_x.setdefault(i, []).append((j, iv))
    for i, terms in by_x.items():
        j_min = min(j for j, _ in terms)
        lo = 0
        for j, iv in terms:
            dj = j - j_min
            if dj == 0:
                lo += iv[0]
            elif iv[0] < 0:
                lo += fx_mul(iv, fx_pow_int(y_max, dj))[0]
        fx_check(lo >= 0, f"polynomial {name} x^{i} not guaranteed >= 0 on (0, y_max]")


def fx_verify_bundle(
    cert: dict,
    use_positive_control: bool = False,
    overrides: dict | None = None,
) -> dict:
    one = (FX_ONE, FX_ONE)
    two = (FX_TWO, FX_TWO)

    ext = cert["external_inputs"]
    V_p = fx_parse_rat_pair(ext["V"], "V")
    h_p = fx_parse_rat_pair(ext["h"], "h")
    B_rem_p = fx_parse_rat_pair(ext["B_rem_upper"], "B_rem_upper")
    C_p = fx_parse_rat_pair(ext["C_twin_upper"], "C_twin_upper")
    W_wheel = ext["wheel_W"]
    fx_check(type(W_wheel) is int and W_wheel == 105, "wheel_W must be 105")
    fx_check(V_p == (43399, 1000) and h_p == (35, 100), "external (V, h) mismatch")
    fx_check(B_rem_p[0] * (10 ** 23) >= 184158884967281558953693 * B_rem_p[1], "B_rem understated")
    fx_check(C_p[0] * (10 ** 6) >= 1320324 * C_p[1], "C_twin understated")

    params = cert["parameters"]
    if use_positive_control:
        pc = cert["positive_control_v2"]
        lam_p = (1, 1)
        t_p = fx_parse_rat_pair(pc["t"], "pc.t")
        a_p = fx_parse_rat_pair(pc["a"], "pc.a")
        B0_p = fx_parse_rat_pair(pc["B0"], "pc.B0")
        x0b_p = fx_parse_rat_pair(pc["x0_b"], "pc.x0_b")
        x1b_p = fx_parse_rat_pair(pc["x1_b"], "pc.x1_b")
        x0r_p = fx_parse_rat_pair(pc["x0_r"], "pc.x0_r")
        x1r_p = fx_parse_rat_pair(pc["x1_r"], "pc.x1_r")
        tgt_p = fx_parse_rat_pair(pc["target_upper_bound"], "pc.target_upper_bound")
    else:
        lam_p = fx_parse_rat_pair(cert["sieve_weight"]["lambda"], "lambda")
        t_p = fx_parse_rat_pair(params["t"], "t")
        a_p = fx_parse_rat_pair(params["a"], "a")
        B0_p = fx_parse_rat_pair(params["B0"], "B0")
        x0b_p = fx_parse_rat_pair(params["x0_b"], "x0_b")
        x1b_p = fx_parse_rat_pair(params["x1_b"], "x1_b")
        x0r_p = fx_parse_rat_pair(params["x0_r"], "x0_r")
        x1r_p = fx_parse_rat_pair(params["x1_r"], "x1_r")
        tgt_p = fx_parse_rat_pair(cert["target_upper_bound"], "target_upper_bound")

    P_split = params["P_split"]
    M_ramp = params["M_ramp"]
    step_num = params["t_grid_num"]
    step_den = params["t_grid_den"]
    t0_p = fx_parse_rat_pair(params["t0"], "t0")
    tend_p = fx_parse_rat_pair(params["t_end"], "t_end")
    N_zeta = params["N_zeta"]
    P0_euler = params["P0_euler"]

    ch1_ov = None
    ch2_ov = None
    if overrides:
        if "lam" in overrides:
            lam_p = overrides["lam"]
        if "t" in overrides:
            t_p = overrides["t"]
        if "a" in overrides:
            a_p = overrides["a"]
        if "B0" in overrides:
            B0_p = overrides["B0"]
        if "x0_b" in overrides:
            x0b_p = overrides["x0_b"]
        if "x1_b" in overrides:
            x1b_p = overrides["x1_b"]
        if "x0_r" in overrides:
            x0r_p = overrides["x0_r"]
        if "x1_r" in overrides:
            x1r_p = overrides["x1_r"]
        if "target_ub" in overrides:
            tgt_p = overrides["target_ub"]
        if "c_half1_override" in overrides:
            ch1_ov = overrides["c_half1_override"]
        if "c_half2_override" in overrides:
            ch2_ov = overrides["c_half2_override"]

    fx_check(type(P_split) is int and 0 <= P_split <= 200, "P_split out of range")
    fx_check(type(M_ramp) is int and 1 <= M_ramp <= 512, "M_ramp out of range")
    fx_check(step_num > step_den and step_den > 0, "invalid step factor")
    fx_check(lam_p[0] >= lam_p[1] and lam_p[1] > 0, "lambda must be >= 1")
    fx_check(t_p[0] * 20 >= t_p[1] and t_p[0] <= t_p[1], "t out of [0.05, 1.0]")
    fx_check(a_p[0] * 100 >= 51 * a_p[1] and a_p[0] * 100 <= 99 * a_p[1], "a out of (0.5, 1)")
    fx_check(B0_p[0] * 100 >= 2 * B0_p[1] and B0_p[0] <= B0_p[1], "B0 out of range")
    fx_check(x0b_p[0] >= 2 * x0b_p[1] and x0r_p[0] >= 2 * x0r_p[1], "x0 must be >= 2")
    fx_check(x1b_p[0] >= x1b_p[1] and x1r_p[0] >= x1r_p[1], "x1 must be >= 1")
    fx_check(B0_p[0] * x0r_p[1] < x0r_p[0] * B0_p[1], "B0 < x0_r violated")

    V = fx_from_rat(*V_p)
    h = fx_from_rat(*h_p)
    B_rem = fx_from_rat(*B_rem_p)
    C = fx_from_rat(*C_p)
    t = fx_from_rat(*t_p)
    a = fx_from_rat(*a_p)
    B0 = fx_from_rat(*B0_p)
    x0_b = fx_from_rat(*x0b_p)
    x1_b = fx_from_rat(*x1b_p)
    x0_r = fx_from_rat(*x0r_p)
    x1_r = fx_from_rat(*x1r_p)
    tgt = fx_from_rat(*tgt_p)

    # Sieve weight coefficients (exact integer pairs for cs and lams)
    ln_n, ln_d = lam_p
    is_single = (ln_n == ln_d)
    if is_single:
        c1_p = (1, 1)
        c2_p = (0, 1)
        cs1_p = [(1, 1)]
        lams1_p = [(1, 1)]
        cs2_p = [(1, 1)]
        lams2_p = [(2, 1)]
        I1_iv = (0, 0)
        I2_iv = fx_neg(fx_ln(two))
    else:
        dm = ln_n - ln_d
        c1_p = (ln_n, dm)
        c2_p = (-ln_d, dm)
        cs1_p = [c1_p, c2_p]
        lams1_p = [(1, 1), (ln_n, ln_d)]
        cs2_p = [(ln_n * ln_n, dm * dm), (-2 * ln_n * ln_d, dm * dm), (ln_d * ln_d, dm * dm)]
        lams2_p = [(2, 1), (ln_n + ln_d, ln_d), (2 * ln_n, ln_d)]
        lam_fx = fx_from_rat(ln_n, ln_d)
        I1_iv = fx_div(fx_ln(lam_fx), fx_from_rat(dm, ln_d))
        c1_fx = fx_from_rat(*c1_p)
        c2_fx = fx_from_rat(*c2_p)
        term2 = fx_mul(fx_mul(c1_fx, c1_fx), fx_ln(two))
        term1p = fx_mul(fx_scale_int(fx_mul(c1_fx, c2_fx), 2), fx_ln(fx_add(one, lam_fx)))
        term2l = fx_mul(fx_mul(c2_fx, c2_fx), fx_ln(fx_scale_int(lam_fx, 2)))
        I2_iv = fx_neg(fx_add(fx_add(term2, term1p), term2l))

    c1_fx = fx_from_rat(*c1_p)
    D = fx_from_rat(8, 35)
    delta = fx_from_rat(5, 16)
    b_iv = fx_div(delta, C)
    C_over_d = fx_div(C, delta)
    F0 = fx_scale_int(fx_mul(C_over_d, C_over_d), 16)

    B_dec, J0 = fx_mod210_bounds()

    A_iv = (0, 0)
    for pr in (2, 3, 5, 7):
        A_iv = fx_add(A_iv, fx_div_int(fx_ln(fx_from_int(pr)), pr - 1))

    lnt = fx_ln(t)
    ln3 = fx_ln(fx_from_int(3))
    ln105 = fx_ln(fx_from_int(105))
    pi_iv = fx_pi()
    lnpi = fx_ln(pi_iv)
    e_iv = fx_exp(one)
    ev4 = fx_exp(fx_div_int(V, 4))

    z0 = fx_mul(t, ev4)
    fx_check(z0[0] >= (4000 << FX_BITS), "z0 >= 4000 required")
    fx_check(fx_sub(one, fx_inv(z0))[0] >= fx_scale_int(delta, 2)[1], "W(1/z0) >= 2*delta failed")

    # Section 2 tail error check
    min_ratio = fx_div(fx_sub(fx_pow_int(ev4, 3), two), t)
    fx_check(min_ratio[0] >= ((10 ** 10) << FX_BITS), "Section 2 ratio too small")
    em100 = fx_exp(fx_from_int(-100))
    extra_err = fx_from_rat(1, 10 ** 10)
    lhs_s2 = fx_mul(fx_scale_int(c1_fx, 2), fx_mul(fx_add(one, z0), em100))
    rhs_s2 = fx_mul(extra_err, b_iv)
    fx_check(lhs_s2[1] < rhs_s2[0], "Section 2 tail bound failed")

    # 2. Direct C_half for W and W^2
    ws1 = fx_certify_c_half(
        cs1_p, lams1_p, z0, A_iv, I1_iv, b_iv, J0, e_iv,
        t0_p, tend_p, step_num, step_den, P_split, N_zeta, P0_euler,
    )
    ws2 = fx_certify_c_half(
        cs2_p, lams2_p, z0, A_iv, I2_iv, b_iv, J0, e_iv,
        t0_p, tend_p, step_num, step_den, P_split, N_zeta, P0_euler,
    )
    C_h1_hi = ws1["C_half_hi"]
    C_h2_hi = ws2["C_half_hi"]
    if ch1_ov is not None:
        ov_iv = fx_from_rat(*ch1_ov)
        fx_check(ov_iv[0] >= C_h1_hi, "c_half1_override below certified C_half_1")
        C_h1_hi = ov_iv[1]
    if ch2_ov is not None:
        ov_iv = fx_from_rat(*ch2_ov)
        fx_check(ov_iv[0] >= C_h2_hi, "c_half2_override below certified C_half_2")
        C_h2_hi = ov_iv[1]

    z0_sq = fx_root(z0, 2)
    err_G1 = fx_div((0, C_h1_hi), z0_sq)
    err_G2 = fx_div((0, 4 * C_h2_hi), z0_sq)

    # 3. Exact rational eta0 and dI0 (same 10^12-grid floor as V1)
    eta_raw = fx_scale_int(fx_add(fx_add(A_iv, lnt), I1_iv), 4)
    eta2_raw = fx_scale_int(fx_add(fx_add(A_iv, lnt), I2_iv), 4)
    p12 = 10 ** 12
    eta0_n = (eta_raw[0] * p12) >> FX_BITS
    eta0_iv = fx_from_rat(eta0_n, p12)
    dI0_n = ((eta0_iv[0] - eta2_raw[1]) * p12) >> FX_BITS
    dI0_iv = fx_from_rat(dI0_n, p12)
    fx_check(eta0_n > 0 and dI0_n > 0 and (43399 * (10 ** 9) + eta0_n - dI0_n) > 0, "expected eta0 > 0, dI0 > 0, V+eta0-dI0 > 0")

    # Exact integer binary search for c = m / 10^6 satisfying V*(V+eta0)^2 >= (V+c)^3
    # Scale by 10^12: V_12 = 43399 * 10^9, eta0_12 = eta0_n, c_12 = m * 10^6
    V_12 = 43399 * (10 ** 9)
    lhs_cubic = V_12 * ((V_12 + eta0_n) ** 2)
    lo_c, hi_c = 0, 10 * (10 ** 6)
    while lo_c < hi_c:
        mid = (lo_c + hi_c + 1) >> 1
        if lhs_cubic >= (V_12 + mid * (10 ** 6)) ** 3:
            lo_c = mid
        else:
            hi_c = mid - 1
    c_iv = fx_from_rat(lo_c, 10 ** 6)
    c_12 = lo_c * (10 ** 6)
    q2_12 = 2 * eta0_n - 3 * c_12
    q1_24 = eta0_n * eta0_n - 3 * c_12 * c_12
    fx_check(q2_12 > 0 and 2 * q2_12 * V_12 + q1_24 > 0 and lhs_cubic >= (V_12 + c_12) ** 3, "cubic check failed")
    U = fx_add(V, c_iv)

    denom_eps = fx_sub(one, fx_div(fx_scale_int(fx_add(err_G1, extra_err), 4), fx_add(V, eta0_iv)))
    fx_check(denom_eps[0] > 0, "denom_eps <= 0")
    eps_iv = fx_sub(fx_inv(fx_mul(denom_eps, denom_eps)), one)
    eps = (0, eps_iv[1])

    # 4. Main term P_0 with exact F(v) = (1 + eps*E_v)/(v*(v+eta0)^2)
    L = fx_add(V, h)
    fx_check(4 * V_12 + 2 * eta0_n - 3 * dI0_n > 0, "g'(v) deriv check failed")
    fx_check(2 * V_12 * V_12 + (2 * eta0_n - 3 * dI0_n) * V_12 + eta0_n * (eta0_n - dI0_n) > 0, "g(v) decrease failed")
    fx_check(V_12 + eta0_n - dI0_n > 0, "g(v) positivity failed")
    fx_check(eta0_n - dI0_n <= c_12, "eta0 - dI0 <= c required")

    I_ramp_hi = 0
    for k in range(M_ramp):
        sk = fx_from_rat(k, M_ramp)
        sk1 = fx_from_rat(k + 1, M_ramp)
        vk = fx_add(V, fx_mul(h, sk))
        v_eta = fx_add(vk, eta0_iv)
        gk = fx_div(fx_sub(v_eta, dI0_iv), fx_mul(vk, fx_mul(v_eta, v_eta)))
        ant_k = fx_sub(fx_pow_int(sk, 3), fx_div_int(fx_pow_int(sk, 4), 2))
        ant_k1 = fx_sub(fx_pow_int(sk1, 3), fx_div_int(fx_pow_int(sk1, 4), 2))
        int_R = fx_mul(h, fx_sub(ant_k1, ant_k))
        I_ramp_hi += fx_mul(gk, int_R)[1]

    ln_ratio = fx_ln(fx_add(one, fx_div(eta0_iv, L)))
    I_tail = fx_add(
        fx_mul(fx_div(fx_sub(eta0_iv, dI0_iv), fx_mul(eta0_iv, eta0_iv)), ln_ratio),
        fx_div(dI0_iv, fx_mul(eta0_iv, fx_add(L, eta0_iv))),
    )

    s0 = fx_div(fx_from_int(8), U)

    def exp_int(j: int) -> tuple[int, int]:
        d1 = fx_add(one, fx_scale_int(s0, j))
        return fx_mul(
            fx_div(fx_from_int(8), fx_pow_int(U, j)),
            fx_add(fx_inv(d1), fx_div(fx_scale_int(fx_mul(s0, s0), j), fx_mul(d1, d1))),
        )

    pole = fx_mul(
        fx_scale_int(C, 8),
        fx_add(
            fx_add((0, I_ramp_hi), I_tail),
            fx_add(fx_mul(eps, exp_int(2)), fx_mul(err_G2, fx_mul(fx_add(one, eps), exp_int(3)))),
        ),
    )

    # 5. First factor A
    M_val = fx_mul(B0, z0)
    l0 = fx_add(c_iv, fx_scale_int(fx_ln(fx_div(M_val, fx_scale_int(t, 2))), 4))
    fx_check(l0[0] > (8 << FX_BITS), "l0 > 8 required")

    z_psi = fx_add(fx_from_rat(1, 4), fx_div_int(a, 2))
    z3 = fx_add(z_psi, fx_from_int(3))
    psi_iv = fx_sub(
        fx_sub(fx_sub(fx_sub(fx_ln(z3), fx_inv(fx_scale_int(z3, 2))), fx_inv(z_psi)), fx_inv(fx_add(z_psi, one))),
        fx_inv(fx_add(z_psi, two)),
    )
    c8_iv = fx_add(fx_div_int(ln105, 2), fx_div_int(ln3, 15))
    k0 = fx_sub(fx_add(fx_sub(fx_sub(fx_div_int(c_iv, 2), fx_scale_int(lnt, 2)), c8_iv), lnpi), psi_iv)
    k0_lo_iv = (k0[0], k0[0])
    fx_check(k0[0] > 0 and l0[0] > 3 * k0[1], "k0 range check failed")
    half = fx_from_rat(1, 2)
    fx_check(fx_sub(half, fx_div(k0_lo_iv, l0))[0] > 0, "1/2 - k0/l0 <= 0")

    sig = fx_add(half, a)
    diag_c = fx_div_int(fx_add(fx_inv(sig), fx_inv(fx_sub(sig, one))), 2)
    l0_p4 = fx_add(l0, fx_from_int(4))
    term_A1 = fx_mul(
        fx_mul(D, D),
        fx_sub(
            fx_sub(fx_inv(fx_scale_int(l0, 8)), fx_div(k0_lo_iv, fx_scale_int(fx_mul(l0, l0), 8))),
            fx_div(fx_sub(one, fx_div(fx_scale_int(k0_lo_iv, 2), l0)), fx_scale_int(fx_mul(l0_p4, l0_p4), 2)),
        ),
    )
    term_A2 = fx_mul(
        fx_add(fx_div(fx_scale_int(fx_mul(B_dec, D), 2), M_val), fx_div(fx_mul(B_dec, B_dec), fx_mul(M_val, M_val))),
        fx_div(fx_sub(half, fx_div(k0_lo_iv, l0)), fx_mul(l0, l0)),
    )
    term_A3 = fx_mul(
        fx_add(fx_div(D, fx_scale_int(M_val, 2)), fx_div(B_dec, fx_mul(M_val, M_val))),
        fx_div(diag_c, fx_pow_int(l0, 3)),
    )
    first = fx_div(fx_add(fx_add(term_A1, term_A2), term_A3), fx_scale_int(a, 2))

    # 6. Second factor B via exact log-concave 1D moments
    ah = fx_sub(a, half)
    V_eta = fx_add(V, eta0_iv)
    rho_min_iv = fx_sub(fx_sub(fx_neg(fx_inv(V)), fx_div(two, V_eta)), fx_div_int(eps, 8))
    rho_min = (rho_min_iv[0], rho_min_iv[0])
    rho_pmax_iv = fx_add(fx_add(fx_inv(fx_mul(V, V)), fx_div(two, fx_mul(V_eta, V_eta))), fx_div_int(eps, 64))
    rho_pmax = (0, rho_pmax_iv[1])
    alpha_rho = fx_div(U, V_eta)
    fx_check(fx_add(ah, rho_min)[0] > 0, "ah + rho_min <= 0")
    fx_check(fx_sub(ah, fx_div(fx_scale_int(alpha_rho, 3), U))[0] > 0, "ah - 3*alpha_rho/U <= 0")

    w0_iv = fx_from_rat(125, 12)
    c_gamma = fx_from_rat(3, 250)
    c_psi0 = fx_add(
        fx_add(fx_div_int(fx_ln(w0_iv), 2), fx_div(fx_sub(fx_from_rat(25, 16), w0_iv), fx_scale_int(w0_iv, 2))),
        fx_from_rat(4, 75),
    )
    c16 = fx_add(fx_sub(c8_iv, lnpi), c_psi0)

    a0_b = fx_scale_int(fx_ln(fx_div_int(x0_b, 2)), 4)
    a0_r = fx_scale_int(fx_ln(fx_div_int(x0_r, 2)), 4)
    q_sb = fx_sub(fx_sub(fx_sub(fx_add(two, fx_div_int(c_iv, 2)), fx_scale_int(lnt, 2)), c16), fx_scale_int(fx_ln(fx_div_int(x1_b, 2)), 2))
    q_sr = fx_sub(fx_sub(fx_sub(fx_add(two, fx_div_int(c_iv, 2)), fx_scale_int(lnt, 2)), c16), fx_scale_int(fx_ln(fx_div_int(x1_r, 2)), 2))
    q_sb_lo = (q_sb[0], q_sb[0])
    q_sr_lo = (q_sr[0], q_sr[0])
    fx_check(q_sb_lo[0] > 0 and fx_sub(half, fx_div(q_sb_lo, U))[0] > 0, "Q_b positivity failed")
    fx_check(q_sr_lo[0] > 0 and fx_sub(half, fx_div(q_sr_lo, fx_add(U, h)))[0] > 0, "Q_r positivity failed")

    # Log-concave 1D basis {W, U, S, T}
    if is_single:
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
            "T": ((0, 0), 2, one),
        }
    else:
        lam_fx = fx_from_rat(ln_n, ln_d)
        c2_fx = fx_from_rat(*c2_p)
        basis = {
            "W": [(0, c1_fx, one), (0, c2_fx, lam_fx)],
            "U": [(1, c1_fx, one), (1, fx_neg(c1_fx), lam_fx)],
            "S": [(2, c1_fx, one)],
            "T": [(2, fx_mul(c1_fx, lam_fx), lam_fx)],
        }
        maj = {
            "W": (c1_fx, 0, one),
            "U": (c1_fx, 1, one),
            "S": (c1_fx, 2, one),
            "T": (fx_mul(c1_fx, lam_fx), 2, lam_fx),
        }

    disc_fac = fx_div(J0, fx_mul(D, z0))
    Mhat: dict[tuple[str, str], list[tuple[int, int]]] = {}
    for f in ("W", "U", "S", "T"):
        for g in ("W", "U", "S", "T"):
            arr: list[tuple[int, int]] = []
            a1, d1, r1 = maj[f]
            a2, d2, r2 = maj[g]
            for r in range(7):
                integ = (0, 0)
                for df, cf, lf in basis[f]:
                    for dg, cg, lg in basis[g]:
                        p = r + df + dg
                        num_iv = fx_scale_int(fx_mul(cf, cg), fx_factorial(p))
                        den_iv = fx_pow_int(fx_add(lf, lg), p + 1)
                        integ = fx_add(integ, fx_div(num_iv, den_iv))
                p_tot = r + d1 + d2
                R_tot = fx_add(r1, r2)
                if a1 == (0, 0) or a2 == (0, 0):
                    pk = (0, 0)
                elif p_tot == 0:
                    pk = one if (f == "W" and g == "W") else fx_mul(a1, a2)
                else:
                    pk = fx_mul(fx_mul(a1, a2), fx_div(fx_from_int(fx_factorial(p_tot)), fx_pow_int(R_tot, p_tot)))
                val_hi = fx_add(integ, fx_mul(disc_fac, pk))[1]
                arr.append((0, val_hi))
            Mhat[(f, g)] = arr

    def sum2d(poly_x: dict, tA: list, tB: list) -> tuple[int, int]:
        tot_hi = 0
        for deg_k, ck_iv in poly_x.items():
            if ck_iv == (0, 0):
                continue
            fx_check(ck_iv[0] >= 0, f"negative x^{deg_k} coeff in sum2d")
            sub_hi = 0
            for cA, fA, gA in tA:
                fx_check(cA[0] >= 0, "negative coeff in tA")
                for cB, fB, gB in tB:
                    fx_check(cB[0] >= 0, "negative coeff in tB")
                    m1 = Mhat[(fA, fB)]
                    m2 = Mhat[(gA, gB)]
                    sb_hi = 0
                    for r in range(deg_k + 1):
                        sb_hi += fx_scale_int(fx_mul(m1[r], m2[deg_k - r]), fx_binom(deg_k, r))[1]
                    sub_hi += fx_mul(fx_mul(cA, cB), (0, sb_hi))[1]
            tot_hi += fx_mul(ck_iv, (0, sub_hi))[1]
        return 0, tot_hi

    def collapse_y(p_xy: dict) -> dict:
        out: dict = {}
        for (ix, jy), iv in p_xy.items():
            fx_check(jy != 1, "non-integrable y^1")
            sc = one if jy == 0 else fx_inv(fx_scale_int(fx_pow_int(U, jy - 1), jy - 1))
            term = fx_mul(iv, sc)
            if ix in out:
                out[ix] = fx_add(out[ix], term)
            else:
                out[ix] = term
        return out

    P_one = {(0, 0): one}
    xp = {(1, 0): one}
    yp = {(0, 1): one}
    invU = fx_inv(U)
    fx_check(fx_add(one, fx_div(fx_sub(a0_b, fx_from_int(12)), U))[0] > 0, "P x^2 nonnegativity failed")
    fx_check(fx_add(one, fx_div(fx_sub(a0_b, fx_from_int(8)), U))[0] > 0, "P monotonicity failed")

    a0b_hi = (a0_b[1], a0_b[1])
    A0_b = fx_poly_add(P_one, fx_poly_scale(yp, a0b_hi))
    P = fx_poly_mul(
        fx_poly_mul(fx_poly_mul(xp, xp), fx_poly_mul(A0_b, A0_b)),
        fx_poly_add(
            fx_poly_add(P_one, fx_poly_scale(yp, fx_sub(a0b_hi, fx_from_int(12)))),
            fx_poly_scale(fx_poly_mul(xp, yp), fx_div(fx_from_int(12), x0_b)),
        ),
    )
    G_poly = fx_poly_add(
        {(0, 0): half},
        fx_poly_mul(fx_poly_sub(fx_poly_scale(xp, fx_div(two, x1_b)), {(0, 0): q_sb_lo}), yp),
    )
    PGy2 = fx_poly_mul(fx_poly_mul(yp, yp), fx_poly_mul(P, G_poly))

    a0U_b = fx_add(one, fx_div(a0b_hi, U))
    xpB = fx_poly_add(xp, {(0, 0): B0})
    xpB2 = fx_poly_mul(xpB, xpB)
    Pd = fx_poly_add(
        fx_poly_mul(
            fx_poly_sub(xpB2, fx_poly_mul(xp, xp)),
            fx_poly_add({(0, 0): fx_pow_int(a0U_b, 3)}, fx_poly_scale(xp, fx_div(fx_scale_int(fx_pow_int(a0U_b, 2), 12), fx_mul(x0_b, U)))),
        ),
        fx_poly_scale(xpB2, fx_div(fx_scale_int(fx_mul(fx_pow_int(a0U_b, 2), B0), 12), fx_mul(x0_b, U))),
    )

    a0r_hi = (a0_r[1], a0_r[1])
    a0r_lo = (a0_r[0], a0_r[0])
    a0U_r = fx_add(one, fx_div(a0r_hi, U))
    a0Uh_r = fx_add(one, fx_div(a0r_lo, fx_add(U, h)))
    c_pr = fx_add(
        fx_pow_int(a0U_r, 3),
        fx_div(fx_scale_int(fx_mul(fx_pow_int(a0Uh_r, 2), fx_sub(B0, x0_r)), 12), fx_mul(x0_r, fx_add(U, h))),
    )
    fx_check(c_pr[0] > 0, "Pr constant term nonpositive")
    Pr = fx_poly_mul(xpB2, fx_poly_add({(0, 0): c_pr}, fx_poly_scale(xp, fx_div(fx_scale_int(fx_pow_int(a0U_r, 2), 12), fx_mul(x0_r, U)))))
    Pmax = fx_poly_mul(xpB2, fx_poly_add({(0, 0): fx_pow_int(a0U_r, 3)}, fx_poly_scale(xp, fx_div(fx_scale_int(fx_pow_int(a0U_r, 2), 12), fx_mul(x0_r, U)))))
    Gr = fx_poly_add({(0, 0): fx_sub(half, fx_div(q_sr_lo, fx_add(U, h)))}, fx_poly_scale(xp, fx_div(two, fx_mul(x1_r, U))))

    ah_m3y = fx_poly_sub({(0, 0): ah}, fx_poly_scale(yp, fx_scale_int(alpha_rho, 3)))
    fx_check_poly_x_nonneg(P, invU, "P")
    fx_check_poly_x_nonneg(G_poly, invU, "G_poly")
    fx_check_poly_x_nonneg(ah_m3y, invU, "ah_m3y")
    fx_check_poly_x_nonneg(Pd, invU, "Pd")
    fx_check_poly_x_nonneg(Pr, invU, "Pr")
    fx_check_poly_x_nonneg(Gr, invU, "Gr")
    fx_check_poly_x_nonneg(Pmax, invU, "Pmax")

    fac = fx_mul(fx_mul(fx_mul(D, D), fx_pow_int(t, 4)), fx_pow_int(fx_add(one, eps), 2))
    t_WW = [(one, "W", "W")]
    t_UW = [(one, "U", "W"), (one, "W", "U")]

    P_ww = fx_poly_mul(PGy2, fx_poly_mul(ah_m3y, ah_m3y))
    P_wu = fx_poly_mul(PGy2, ah_m3y)
    bulk = fx_mul(
        fac,
        fx_add(
            fx_add(sum2d(collapse_y(P_ww), t_WW, t_WW), fx_div_int(sum2d(collapse_y(P_wu), t_WW, t_UW), 2)),
            fx_div_int(sum2d(collapse_y(PGy2), t_UW, t_UW), 16),
        ),
    )

    PdG = fx_poly_mul(Pd, fx_poly_add({(0, 0): half}, fx_poly_scale(xp, fx_div(two, fx_mul(x1_b, U)))))
    t_H0 = [(ah, "W", "W"), (fx_from_rat(1, 4), "U", "W"), (fx_from_rat(1, 4), "W", "U")]
    shift = fx_mul(fx_mul(fac, fx_div(fx_from_int(4), fx_mul(U, U))), sum2d(collapse_y(PdG), t_H0, t_H0))

    r_sh_raw = fx_sub(ah, fx_div(fx_scale_int(alpha_rho, 3), fx_add(U, h)))
    r_sh = (0, max(0, r_sh_raw[1]))
    t_Hramp = [(fx_add(fx_div(fx_from_rat(6, 5), h), r_sh), "W", "W"), (fx_from_rat(1, 4), "U", "W"), (fx_from_rat(1, 4), "W", "U")]
    ramp = fx_mul(fx_mul(fac, fx_inv(fx_mul(U, U))), sum2d(collapse_y(fx_poly_mul(Pr, Gr)), t_WW, t_Hramp))

    Pmax_x = collapse_y(Pmax)
    rp1 = fx_abs(fx_sub(a, one))[1]
    rp2 = fx_abs(fx_add(fx_sub(a, one), fx_scale_int(rho_min, 2)))[1]
    rp_c = (0, max(rp1, rp2))
    t_Rp = [(rp_c, "W", "W"), (half, "U", "W"), (half, "W", "U")]

    j0_1 = fx_abs(fx_mul(fx_neg(half), ah))[1] + rho_pmax[1]
    j0_2 = fx_abs(fx_mul(fx_add(fx_neg(half), rho_min), fx_add(ah, rho_min)))[1] + rho_pmax[1]
    j0_iv = (0, max(j0_1, j0_2))
    j1_1 = fx_abs(fx_sub(fx_scale_int(a, 4), fx_from_int(5)))[1]
    j1_2 = fx_abs(fx_add(fx_sub(fx_scale_int(a, 4), fx_from_int(5)), fx_scale_int(rho_min, 8)))[1]
    j1_iv = fx_div_int((0, max(j1_1, j1_2)), 16)
    t_Jmaj = [
        (j0_iv, "W", "W"),
        (j1_iv, "U", "W"),
        (j1_iv, "W", "U"),
        (fx_from_rat(1, 8), "U", "U"),
        (fx_from_rat(1, 16), "S", "W"),
        (fx_from_rat(1, 16), "T", "W"),
        (fx_from_rat(1, 16), "W", "S"),
        (fx_from_rat(1, 16), "W", "T"),
    ]
    U3 = fx_pow_int(U, 3)
    h3 = fx_pow_int(h, 3)
    arch = fx_mul(
        fx_mul(fac, c_gamma),
        fx_add(
            fx_add(
                fx_mul(fx_div(fx_from_int(24), fx_mul(h3, U3)), sum2d(Pmax_x, t_WW, t_WW)),
                fx_mul(fx_div(fx_from_rat(24, 5), fx_mul(h, U3)), sum2d(Pmax_x, t_Rp, t_Rp)),
            ),
            fx_mul(fx_div(two, fx_mul(U, U)), sum2d(Pmax_x, t_Jmaj, t_Jmaj)),
        ),
    )

    # J5 (prime terms)
    b0_iv = (0, fx_gamma_third_hi())
    s43_iv = (0, fx_zeta210_hi(4, 3, N_zeta))

    def prime_mom(p_xy: dict) -> tuple[int, int]:
        def bfn(i: int) -> tuple[int, int]:
            v = b0_iv
            if i:
                for ki in range(i + 1):
                    v = fx_mul(v, fx_from_rat(3 * ki + 1, 3))
            return v

        def mfn(j: int) -> tuple[int, int]:
            acc = (0, 0)
            for i in range(j + 1):
                acc = fx_add(acc, fx_scale_int(fx_mul(bfn(i), bfn(j - i)), fx_binom(j, i)))
            return acc

        tot = (0, 0)
        for (i, _), iv in p_xy.items():
            tot = fx_add(tot, fx_mul(iv, mfn(i)))
        return tot

    fx_check(ah[0] > 0 and ah[1] < fx_from_rat(1, 4)[0], "ah out of (0, 1/4)")
    c1_sq = fx_mul(c1_fx, c1_fx)
    hm_c = fx_mul(c1_sq, fx_div_int(fx_exp(fx_sub(fx_scale_int(ah, 4), one)), 4))
    c22 = fx_add(half, fx_div(fx_from_rat(7, 10), U))
    prime_c = fx_scale_int(fx_mul(fx_mul(c22, hm_c), c1_sq), 4)
    z0_m43 = fx_pow_rat(z0, -4, 3)
    H_poly = fx_poly_add({(0, 0): ah}, fx_poly_scale(xp, fx_from_rat(1, 4)))
    arith = fx_mul(
        fx_div(fx_mul(fx_mul(fx_mul(prime_c, fx_pow_int(fx_add(one, eps), 2)), fx_pow_int(t, 4)), fx_mul(s43_iv, z0_m43)), U),
        prime_mom(fx_poly_mul(Pmax, fx_poly_add(P_one, fx_poly_scale(H_poly, fx_from_int(3))))),
    )

    # J6 (conductor-1 pole term)
    c_pole_sum = (0, 0)
    for i, iv in Pmax_x.items():
        c_pole_sum = fx_add(c_pole_sum, fx_scale_int(fx_mul(iv, c1_sq), fx_factorial(i)))
    C_pole = fx_mul(fx_add(half, fx_inv(z0)), c_pole_sum)
    triv_c = fx_div_int(fx_sub(fx_mul(a, a), fx_from_rat(1, 4)), 4)
    triv = fx_div(
        fx_scale_int(fx_mul(fx_mul(triv_c, fx_pow_int(fx_add(one, eps), 2)), fx_mul(fx_pow_int(t, 4), C_pole)), 4),
        fx_mul(fx_mul(U, U), z0),
    )

    second = fx_add(fx_add(fx_add(bulk, shift), fx_add(ramp, arch)), fx_add(arith, triv))
    rad = fx_mul(fx_pow_int(fx_scale_int(fx_mul(delta, F0), 8), 2), fx_mul(first, second))
    zeros_hi = fx_root((rad[1], rad[1]), 2)[1]
    zeros = (0, zeros_hi)

    upper = fx_add(fx_add(B_rem, pole), zeros)
    fx_check(
        upper[1] < tgt[0],
        f"V2 upper bound {fx_fmt_ceil(upper[1], 10)} >= target {fx_fmt_floor(tgt[0], 10)}",
    )

    return {
        "verifier": "V2_pure_int_128bit",
        "mode": "positive_control_v2" if use_positive_control else "record_hypo2_lam5",
        "lambda": f"{lam_p[0]}/{lam_p[1]}",
        "A_lo": fx_fmt_floor(A_iv[0], 12),
        "A_hi": fx_fmt_ceil(A_iv[1], 12),
        "I1_lo": fx_fmt_floor(I1_iv[0], 12),
        "I1_hi": fx_fmt_ceil(I1_iv[1], 12),
        "I2_lo": fx_fmt_floor(I2_iv[0], 12),
        "I2_hi": fx_fmt_ceil(I2_iv[1], 12),
        "eta0": f"{eta0_n // p12}.{eta0_n % p12:012d}",
        "dI0": f"{dI0_n // p12}.{dI0_n % p12:012d}",
        "c": f"{lo_c}/1000000",
        "U": f"{(V_12 + c_12) // p12}.{(V_12 + c_12) % p12:012d}",
        "z0_lo": fx_fmt_floor(z0[0], 6),
        "C_half_1": fx_fmt_ceil(C_h1_hi, 8),
        "C_half_2": fx_fmt_ceil(C_h2_hi, 8),
        "I_B_1": fx_fmt_ceil(ws1["I_B_hi"], 8),
        "I_B_2": fx_fmt_ceil(ws2["I_B_hi"], 8),
        "eps": fx_fmt_ceil(eps[1], 10),
        "B_rem": fx_fmt_ceil(B_rem[1], 12),
        "pole_P0": fx_fmt_ceil(pole[1], 12),
        "first_A": fx_fmt_ceil(first[1], 14),
        "second_B": fx_fmt_ceil(second[1], 14),
        "J1_bulk": fx_fmt_ceil(bulk[1], 14),
        "J2_shift": fx_fmt_ceil(shift[1], 14),
        "J3_ramp": fx_fmt_ceil(ramp[1], 14),
        "J4_arch": fx_fmt_ceil(arch[1], 14),
        "J5_arith": fx_fmt_ceil(arith[1], 14),
        "J6_triv": fx_fmt_ceil(triv[1], 14),
        "zeros": fx_fmt_ceil(zeros[1], 12),
        "upper_bound_ceil_12d": fx_fmt_ceil(upper[1], 12),
        "target_upper_bound": f"{tgt_p[0]}/{tgt_p[1]}",
        "margin_floor_10d": fx_fmt_floor(tgt[0] - upper[1], 10),
    }


def main() -> int:
    t0 = time.monotonic()
    here = pathlib.Path(__file__).resolve().parent
    cert_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else here.joinpath("c81a_certificate.json")
    cert = fx_load_json_strict(cert_path)
    res_rec = fx_verify_bundle(cert, use_positive_control=False)
    res_pc = fx_verify_bundle(cert, use_positive_control=True)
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
