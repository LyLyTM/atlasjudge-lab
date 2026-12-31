from fractions import Fraction
import atlasjudge_lab as L
i=L.inflation(); print(f"1) Tu cham +17,7 vs judge khac ~10: phong {float(i['points']):.1f} diem, {float(i['ratio']):.2f}x, phan vong tron {float(i['circular_share'])*100:.1f}% headline")
b=L.inflation_rounding_band(); print(f"   'About 10' lam tron: phong [{float(b['points'][0]):.1f};{float(b['points'][1]):.1f}] diem, ti so [{float(b['ratio'][0]):.3f};{float(b['ratio'][1]):.3f}]")
print("2) Gain khong dieu kien theo ti le run loop chay f:", {str(f): float(L.unconditional_gain(f)) for f in [Fraction(1,4),Fraction(1,2),Fraction(3,4),Fraction(1)]})
print("3) Sign test k/14 run duong p mot phia:", {k: round(float(L.sign_test_p(k)),4) for k in range(8,15)}, "| k toi thieu p<0,05:", L.min_positive_for_alpha())
print(f"   SE don vi dataset (n=3) rong hon config (n=14) {L.cluster_se_ratio():.2f}x")
g=L.tas_gap(); print(f"4) TAS chenh {float(g['points']):.2f} (+{float(g['relative'])*100:.1f}% tuong doi), topics {float(g['topic_ratio']):.3f}x; p<0,001 => SE<{L.tas_implied_se_max():.4f}, SD gop <{L.tas_implied_sd_max_topic_unit():.3f} neu don vi topic 77 vs 8")
c=L.cost_band(); p=L.projection_factor(); print(f"5) Chi phi re {float(c['width_ratio']):.1f}x be rong dai, tiet kiem {float(c['saving_lo'])*100:.2f}-{float(c['saving_hi'])*100:.2f}%; 5M chieu tu 100K = {p['vs_max_dataset']}x ngoai suy, {p['hours_linear']} gio tuyen tinh o 500K/gio")
print("6) Baseline -> loi con lai, cat loi tuong doi:", [(b,float(e),round(float(r)*100,1)) for b,e,r in L.baseline_scenarios()], "| baseline toi da", float(L.max_baseline()))
print(f"   Chon max trong 14 config: ky vong max nhieu chuan hoa ~{L.selection_bias_factor():.2f} sigma")
