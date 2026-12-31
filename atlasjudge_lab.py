"""Kiểm chứng số học abstract ATLAS (arXiv:2612.47363).

Chỉ dùng số in trong abstract; mọi suy luận ghi rõ giả định.
Thư viện chuẩn thuần, Fraction cho số hữu tỉ.
"""
from fractions import Fraction
from math import comb, sqrt

SELF_GAIN = Fraction(177, 10)      # +17,7 điểm, chấm bởi chính labeling LLM
CROSS_GAIN = Fraction(10)          # ~10 điểm pooled, 2 judge họ khác
CONFIGS, DATASETS = 14, 3
TOPICS_ATLAS, TOPICS_TNT = 77, 8
TAS_ATLAS, TAS_TNT = Fraction(617, 100), Fraction(538, 100)
COST_LO, COST_HI = 71, 213

def inflation():
    """Phần phồng khi tự chấm so judge họ khác."""
    diff = SELF_GAIN - CROSS_GAIN
    return {"points": diff, "ratio": SELF_GAIN / CROSS_GAIN,
            "circular_share": diff / SELF_GAIN}

def inflation_rounding_band():
    """'About 10' làm tròn tới nguyên: cross trong [9,5; 10,5]."""
    lo, hi = Fraction(19, 2), Fraction(21, 2)
    return {"points": (SELF_GAIN - hi, SELF_GAIN - lo),
            "ratio": (SELF_GAIN / hi, SELF_GAIN / lo)}

def unconditional_gain(frac_ran):
    """Pooled gain chỉ 'where the loop ran': gain không điều kiện = 10*f."""
    return CROSS_GAIN * frac_ran

def sign_test_p(k, n=CONFIGS):
    """p một phía P(X>=k) cho k/14 run dương, H0 p=1/2."""
    return Fraction(sum(comb(n, i) for i in range(k, n + 1)), 2 ** n)

def min_positive_for_alpha(alpha=Fraction(5, 100), n=CONFIGS):
    for k in range(n + 1):
        if sign_test_p(k, n) < alpha:
            return k
    return None

def cluster_se_ratio():
    """SE nếu đơn vị là dataset (n=3) so config (n=14): sqrt(14/3)."""
    return sqrt(CONFIGS / DATASETS)

def tas_gap():
    diff = TAS_ATLAS - TAS_TNT
    return {"points": diff, "relative": diff / TAS_TNT,
            "topic_ratio": Fraction(TOPICS_ATLAS, TOPICS_TNT)}

def tas_implied_se_max(z=3.2905):
    """p<0,001 hai phía => |z|>3,2905 => SE < diff/z."""
    return float(TAS_ATLAS - TAS_TNT) / z

def tas_implied_sd_max_topic_unit():
    """Nếu đơn vị chấm là topic (77 vs 8), Welch SE = s*sqrt(1/77+1/8)."""
    return tas_implied_se_max() / sqrt(1 / TOPICS_ATLAS + 1 / TOPICS_TNT)

def cost_band():
    return {"width_ratio": Fraction(COST_HI, COST_LO),
            "saving_lo": 1 - Fraction(1, COST_LO),
            "saving_hi": 1 - Fraction(1, COST_HI)}

def projection_factor():
    """5M document chiếu từ dataset tối đa 100K; 500K/giờ => 5M mất 10 giờ tuyến tính."""
    return {"vs_max_dataset": Fraction(5_000_000, 100_000),
            "hours_linear": Fraction(5_000_000, 500_000)}

def baseline_scenarios(baselines=(30, 50, 70, 80)):
    """+17,7 điểm không kèm baseline: cắt lỗi tương đối phụ thuộc baseline."""
    out = []
    for b in baselines:
        err0 = Fraction(100 - b)
        err1 = err0 - SELF_GAIN
        out.append((b, err1, SELF_GAIN / err0))
    return out

def max_baseline():
    return 100 - SELF_GAIN  # 82,3

def selection_bias_factor(n=CONFIGS):
    """E[max của n biến chuẩn hoá] xấp xỉ Blom: Phi^-1((n-0,375)/(n+0,25))."""
    from statistics import NormalDist
    return NormalDist().inv_cdf((n - 0.375) / (n + 0.25))
