# 2026-09-03 — Unit price on a growing certificate pool

## What happened

After dropping the mint-time rate `w = dc/dp`, the working recommendation became `v = pool / certificates outstanding`, with leftover left in the pot and burn on withdraw. A variant `v = pool / (capped N)` was the other way to get a “decent” unit price.

## Why it went wrong

A unit price on a **stock** that grows, with burn-on-withdraw and no lapse, is a free option on pool growth. Holders wait; then they all exercise. The earmarked pot sits idle (cannot be invested). Same-year deduction of a success fee never happens, so profit can be taxed at Refaqt and again at the contributors’ BVs. Capping `N` only moves the price into the GA, and calibrating that cap to an ROI **is** a euro price on contribution points.

## Prevention rule

Do not give contribution certificates a euro spot price, including payout-time `v = pool / N`. Split **this year’s** budget across weights (default-in). Do not burn at a **unit FX** (euros per token, the same for everyone) for taking a vintage. Do amortize `p` by the fraction of remaining opened cap just allocated ([ADR 2026-09-08](../decisions/2026-09-08_p-burn-remaining-cap.md)). Do not recycle leftover into the certificate pot. Do not choose a denominator or a rate to hit a target ROI on points. A fee cap on **documented effort** is not a unit price of `p`: do not treat `(k × E) / Δp` as a grant-time conversion rate (unit FX: euros per token at mint), and do not publish it. Do not leave paid-off `p` outstanding ([unburned `p` after the cap](2026-09-08_unburned-p-after-cap.md)).

*Relaxed 2026-12-16 for a path that uses [ADR 2026-12-16](../decisions/2026-12-16_member-transfer-and-price-allowed-when-needed.md): such a path may state `v = pool / N`. The reasons above still hold for it, and the path must handle them ([pool-price token §5](../../token-system-design/paths/pool-price-token/README.md#5-how-the-price-moves)).*

## Related

- [token-system-design/parked/vintage-pools.md](../../token-system-design/parked/vintage-pools.md)
- [docs/decisions/2026-09-03_vintage-pools-no-unit-price.md](../decisions/2026-09-03_vintage-pools-no-unit-price.md)
- [docs/decisions/2026-09-04_fee-cap-not-unit-price.md](../decisions/2026-09-04_fee-cap-not-unit-price.md)
- [docs/decisions/2026-09-08_p-burn-remaining-cap.md](../decisions/2026-09-08_p-burn-remaining-cap.md)
- [docs/mistakes/2026-09-08_unburned-p-after-cap.md](2026-09-08_unburned-p-after-cap.md)
