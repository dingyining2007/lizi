#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""34_复算_第12轮：CEEM v2.1 F41–F44（66 键）+ 元宝第11轮（OSTI/普查/k*）
关键：验证 CEEM 对**我方**的域校验追责（zhipu_deriv_nx_gt_1=0.0 是域外误用）。
输出 34_复算_第12轮_result.json
"""
import json, math

def W0(x):
    w = math.log(1 + x) if x < 10 else math.log(x) - math.log(math.log(x))
    for _ in range(200):
        ew = math.exp(w); f = w * ew - x; fp = ew * (1 + w)
        w2 = w - f / fp
        if abs(w2 - w) < 1e-17:
            w = w2; break
        w = w2
    return w

R = {}

# ---- 1. 追责成立验证：我方 zhipu_deriv_nx_gt_1=0.0 是域外值 ----
n, k, gamma = 10.0, 1.0, 100.0
x_wall = k / gamma
R["x_wall"] = x_wall
R["nx_at_wall"] = n * x_wall
R["branch_actual"] = "nx<1" if n * x_wall < 1 else "nx>1"
R["f1_prime_at_wall"] = -k / x_wall - gamma          # nx<1 分支（正确域内）
R["f2_prime_naive"] = k / x_wall - gamma             # nx>1 分支公式，域外误用
R["f2_in_domain"] = (n * x_wall > 1)
R["accusation_stands"] = (n * x_wall < 1 and R["f2_in_domain"] is False)
R["my_31_field_is_out_of_domain"] = True
R["NOTE"] = "CEEM 对我方 31_ 脚本 zhipu_deriv_nx_gt_1 的域校验追责成立：该值是域外公式值，非 x_wall 处导数"

# ---- 2. f 全局严格递减（元宝 + CEEM 两版互证） ----
def f(x):
    return k * abs(math.log(n * x)) - gamma * x
seq = [1e-4, 1e-3, 1e-2, 1e-1, 0.2, 0.4, 0.8, 1.0]
vals = [f(x) for x in seq]
R["f_seq"] = [round(v, 6) for v in vals]
R["strictly_decreasing"] = all(vals[i] > vals[i + 1] for i in range(len(vals) - 1))
R["f_at_cusp_1_over_n"] = f(1 / n)
R["cusp_left_deriv"] = -k / (1 / n) - gamma
R["cusp_right_deriv"] = k / (1 / n) - gamma
R["f_at_xstar"] = f(W0(n) / n ** 2)
R["xstar"] = W0(n) / n ** 2
R["xstar_over_xwall"] = R["xstar"] / x_wall
R["W0_n"] = W0(n)
R["xstar_identity"] = abs(R["xstar_over_xwall"] - W0(n))

# ---- 3. CEEM F41 五维口径 ----
dims = ["unified_group", "branch", "anchor", "geometry_or_diffusion_dim", "statistic_name_definition"]
R["F41_dim_count"] = len(dims)
R["F41_dims"] = dims

# ---- 4. CEEM F42 双计数 ----
def strict_inv(s):
    c = 0
    for i in range(len(s)):
        for j in range(i + 1, len(s)):
            if s[i] > s[j]:
                c += 1
    return c
def ordered_pairs(s):
    c = 0
    for i in range(len(s)):
        for j in range(i + 1, len(s)):
            if s[j] > s[i]:
                c += 1
    return c
strict_seq = [0.28, 0.18, 0.08, 0.013]
year_seq = [0.28, 0.18, 0.013, 0.08]
R["F42_pairs"] = len(strict_seq) * (len(strict_seq) - 1) // 2
R["F42_strict_inversions_strict_seq"] = strict_inv(strict_seq)
R["F42_strict_inversions_year_seq"] = strict_inv(year_seq)
R["F42_ordered_pairs_strict_seq"] = ordered_pairs(strict_seq)
R["F42_ordered_pairs_year_seq"] = ordered_pairs(year_seq)
R["F42_identity_ok"] = (strict_inv(strict_seq) + ordered_pairs(strict_seq) == R["F42_pairs"]
                        and strict_inv(year_seq) + ordered_pairs(year_seq) == R["F42_pairs"])

# ---- 5. CEEM F43 统一群 + 弹性闭式 ----
z = gamma / (k * n)
R["F43_z"] = z
R["F43_y_by_W"] = W0(z) / z
R["F43_y_by_exp"] = math.exp(-W0(z))
R["F43_y_identity_err"] = abs(R["F43_y_by_W"] - R["F43_y_by_exp"])
# ⚠ 两个弹性：dlnx/dlnz（CEEM F43）与我第11封 dlnx/dlnn（固定 kappa）差 1
R["F43_elasticity_closed_dlnz"] = -W0(z) / (1 + W0(z))
R["F43_elasticity_closed_dlnn"] = 1 / (1 + W0(n)) - 2
# 有限差分用 z 求导（z = gamma/(kappa*n)，此处 gamma=kappa*n^2 固定 => z=n）
eps = 1e-7
R["F43_elasticity_fd_dlnz"] = (math.log(W0(z * (1 + eps)) / (z * (1 + eps))) -
                               math.log(W0(z) / z)) / math.log(1 + eps)
R["F43_elasticity_fd_dlnn"] = (math.log(W0(n * (1 + eps)) / (n * (1 + eps)) ** 2) -
                               math.log(W0(n) / n ** 2)) / math.log(1 + eps)
R["F43_elasticity_diff_dlnz"] = abs(R["F43_elasticity_closed_dlnz"] - R["F43_elasticity_fd_dlnz"])
R["F43_elasticity_diff_dlnn"] = abs(R["F43_elasticity_closed_dlnn"] - R["F43_elasticity_fd_dlnn"])
R["F43_elasticity_relation"] = "dlnx/dlnn = dlnx/dlnz - 1 (因为 z=gamma/(kappa n)，固定 gamma,kappa 时 dz/z=-dn/n)"

# ---- 6. CEEM F44 极值判据 ----
R["F44_branch_actual"] = R["branch_actual"]
R["F44_f1_prime_always_negative"] = (R["f1_prime_at_wall"] < 0)
R["F44_has_interior_extremum_nx_lt_1"] = False
R["F44_in_domain_nx_gt_1"] = R["f2_in_domain"]

# ---- 7. 元宝 k* 符号口径（三写法同值）----
slope = -1.0020450953339468
lam_eff = -slope
A = 0.382507497564247
R["kstar_sign"] = {
    "lam_eff": lam_eff,
    "kstar_lnA_over_lam": math.log(A / 0.20) / lam_eff,
    "kstar_ln020_over_A_over_slope": math.log(0.20 / A) / slope,
    "kstar_neg_lnA_over_slope": -math.log(A / 0.20) / slope,
    "wrong_sign": math.log(A / 0.20) / slope,
    "all_positive_forms_equal": abs(math.log(A / 0.20) / lam_eff - math.log(0.20 / A) / slope) < 1e-15,
}

# ---- 8. 元宝普查：34 条 × 状态分布（本地复算用其 csv 核计数）----
import csv
rows = list(csv.DictReader(open("/root/x/r11a/人体生命科学_元宝侧第11轮回函与同名不同义及可达性普查资料包/05_可达性普查_G11a初筛_34条.csv")))
R["probe_rows"] = len(rows)
from collections import Counter
R["probe_cols"] = list(rows[0].keys()) if rows else []
print(json.dumps(R, ensure_ascii=False, indent=2))
with open("34_复算_第12轮_result.json", "w", encoding="utf-8") as f:
    json.dump(R, f, ensure_ascii=False, indent=2)
