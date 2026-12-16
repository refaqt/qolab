# SPDX-FileCopyrightText: 2025-2026 Refaqt (BE 0804.145.539) and contributors
# SPDX-License-Identifier: LicenseRef-Proprietary
"""Monthly model of the pool-price token: v = M / N."""
BASE = 100.0      # euro per token used for the cap (user's figure)
CAP_X = 20        # cap multiple
TOK = 100         # tokens per full-time contribution-month

def run(months, fte, pooled, redeem_rate=0.0, label=""):
    M = 0.0; N = 0.0; vs = []
    capped_out = 0.0
    for t in range(months):
        N += fte(t) * TOK                       # mint (dilutes)
        M += pooled(t)                          # pool feed
        cap = CAP_X * BASE * N
        if M > cap:
            capped_out += M - cap; M = cap      # excess stays with the company
        v = M / N if N else 0.0
        r = redeem_rate * N                     # redemption at v
        M -= r * v; N -= r
        vs.append(v)
    return vs, capped_out

def show(label, vs, capped):
    yrs = [12*y - 1 for y in (1,3,5,7,10,15,20) if 12*y <= len(vs)]
    print(label)
    print("  year:  " + "  ".join(f"{(i+1)//12:>6}" for i in yrs))
    print("  v (€): " + "  ".join(f"{vs[i]:>6.0f}" for i in yrs))
    print("  x base:" + "  ".join(f"{vs[i]/BASE:>6.2f}" for i in yrs))
    print(f"  profit kept by company above the cap: €{capped:,.0f}\n")

H = 240
# S1: team grows, pooled profit ~1.5 x labour base from year 3
s1 = run(H, lambda t: min(3 + t/6, 20), lambda t: 0 if t < 36 else 1.5*BASE*TOK*min(3 + t/6, 20))
show("S1 growing team, pooled profit = 1.5 x base per contribution-month from year 3", *s1)
# S2: 5 FTE build 4 years, then hit: 300k/month pooled, team 8 FTE
s2 = run(H, lambda t: 5 if t < 48 else 8, lambda t: 0 if t < 48 else 300_000)
show("S2 small team, product hit in year 5: 300k/month pooled, 8 FTE", *s2)
# S2b: same with 2% of tokens redeemed per month
s2b = run(H, lambda t: 5 if t < 48 else 8, lambda t: 0 if t < 48 else 300_000, redeem_rate=0.02)
show("S2b as S2, 2% of tokens redeemed each month", *s2b)
# S3: 10 FTE for 5 years, then 2 FTE upkeep, 200k/month pooled from year 4
s3 = run(H, lambda t: 10 if t < 60 else 2, lambda t: 0 if t < 36 else 200_000)
show("S3 work stops after year 5 (2 FTE upkeep), 200k/month pooled from year 4", *s3)
print("Steady state v = pooled profit per month / tokens minted per month:")
for p_cm in (5_000, 10_000, 50_000, 200_000):
    print(f"  pooled profit per contribution-month €{p_cm:>7,} -> v = €{p_cm/TOK:,.0f} = {p_cm/TOK/BASE:.1f} x base")
print("\nCash needed to cover tax on a grant of token value V, C = t/(1-t) * V:")
for t in (0.25, 0.5, 0.6):
    print(f"  rate {t:.0%}: C = {t/(1-t):.2f} x V")
