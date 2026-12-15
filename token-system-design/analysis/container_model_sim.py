# SPDX-FileCopyrightText: 2025-2026 Refaqt (BE 0804.145.539) and contributors
# SPDX-License-Identifier: LicenseRef-Proprietary
"""Compare the proposed container model with the live option-2 one-row ceiling.

Design input only. All numbers are illustrations, not chosen parameters.

Run: python3 token-system-design/analysis/container_model_sim.py

Both models get the same documented effort: one full-time month = 100 containers
of EUR 100 = EUR 10,000 (the same figure used as the monthly band for option 2).
Both split the yearly pool by the square root of each person's remaining ceiling,
and re-split what a row cannot absorb.

Container model (as proposed 2026-12-15):
  - each month a contributor receives 100 x phi containers of EUR 100;
  - every container grows by EUR 10 a month, up to EUR 1,000;
  - at the end of the year the pool is split by sqrt(total unfilled container size);
  - each person's share fills their containers, newest first (LIFO);
  - a filled container stops growing (it is exchanged / invoiced).
  The variant "fifo" fills the oldest first, to show what the order does.

Option 2 (live spec section 5): one row, U = max(0, E(n-1) - A(n)),
  O = min(O + r U, (k - 1) E), cap = E + O, rem = cap - A; r = 0.25, k = 3.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

CONTAINER_START = 100.0
CONTAINER_GROWTH = 10.0  # per month
CONTAINER_MAX = 1000.0
CONTAINERS_PER_FULL_MONTH = 100.0
BAND = CONTAINERS_PER_FULL_MONTH * CONTAINER_START  # EUR 10,000 per full-time month
R, K = 0.25, 3.0
YEARS = 20


# phi per year, by contributor; 0 means no work that year
def profile(name: str, year: int) -> float:
    if name == "A full-time yrs 1-5":
        return 1.0 if year <= 5 else 0.0
    if name == "B quarter-time yrs 1-12":
        return 0.25 if year <= 12 else 0.0
    if name == "C one-off yr 1":
        return 0.1 if year == 1 else 0.0
    if name == "D full-time from yr 3":
        return 1.0 if 3 <= year <= 12 else 0.0
    raise KeyError(name)


PEOPLE = ["A full-time yrs 1-5", "B quarter-time yrs 1-12", "C one-off yr 1", "D full-time from yr 3"]


def yearly_effort(year: int) -> float:
    return sum(profile(p, year) * 12 * BAND for p in PEOPLE)


def base(y: int) -> float:
    """Yearly effort; after the last year of work the company keeps earning at that level."""
    return yearly_effort(min(y, 12))


POOLS = {
    # pool equals the euro effort documented in the same year
    "pays 1x effort every year": lambda y: 1.0 * base(y),
    # nothing for four years, then 1.5x the yearly effort
    "pays from year 5 (1.5x)": lambda y: 0.0 if y <= 4 else 1.5 * base(y),
    # a weak company: 30% of the yearly effort, from year 1
    "pays 0.3x effort every year": lambda y: 0.3 * base(y),
}


def sqrt_split(pool: float, rem: dict[str, float]) -> dict[str, float]:
    """Split by sqrt(rem), cap each at rem, re-split the excess."""
    alloc = {p: 0.0 for p in rem}
    left = pool
    for _ in range(50):
        open_rows = [p for p in rem if rem[p] - alloc[p] > 1e-9]
        if left <= 1e-9 or not open_rows:
            break
        w = {p: math.sqrt(rem[p] - alloc[p]) for p in open_rows}
        tot = sum(w.values())
        spent = 0.0
        for p in open_rows:
            give = min(left * w[p] / tot, rem[p] - alloc[p])
            alloc[p] += give
            spent += give
        left -= spent
    return alloc


@dataclass
class ContainerRow:
    cohorts: list = field(default_factory=list)  # [created_month, count]

    def size(self, created: int, month: int) -> float:
        return min(CONTAINER_MAX, CONTAINER_START + CONTAINER_GROWTH * (month - created))

    def rem(self, month: int) -> float:
        return sum(n * self.size(c, month) for c, n in self.cohorts)

    def fill(self, amount: float, month: int, order: str) -> None:
        self.cohorts.sort(key=lambda x: x[0], reverse=(order == "lifo"))
        for co in self.cohorts:
            if amount <= 1e-9:
                break
            s = self.size(co[0], month)
            take = min(co[1], amount / s)
            co[1] -= take
            amount -= take * s
        self.cohorts = [co for co in self.cohorts if co[1] > 1e-9]


def run_containers(pool_fn, order: str):
    rows = {p: ContainerRow() for p in PEOPLE}
    effort = {p: 0.0 for p in PEOPLE}
    paid = {p: 0.0 for p in PEOPLE}
    for year in range(1, YEARS + 1):
        for m in range(12):
            month = (year - 1) * 12 + m
            for p in PEOPLE:
                phi = profile(p, year)
                if phi:
                    rows[p].cohorts.append([month, CONTAINERS_PER_FULL_MONTH * phi])
                    effort[p] += phi * BAND
        end = year * 12  # year-end valuation month
        rem = {p: rows[p].rem(end) for p in PEOPLE}
        alloc = sqrt_split(pool_fn(year), rem)
        for p in PEOPLE:
            rows[p].fill(alloc[p], end, order)
            paid[p] += alloc[p]
    end = YEARS * 12
    return {p: (paid[p] / effort[p], rows[p].rem(end) / effort[p]) for p in PEOPLE}


def run_option2(pool_fn):
    E = {p: 0.0 for p in PEOPLE}
    A = {p: 0.0 for p in PEOPLE}
    O = {p: 0.0 for p in PEOPLE}
    for year in range(1, YEARS + 1):
        E_prev = dict(E)
        for p in PEOPLE:
            E[p] += profile(p, year) * 12 * BAND
        rem = {p: max(0.0, E[p] + O[p] - A[p]) for p in PEOPLE}
        alloc = sqrt_split(pool_fn(year), rem)
        for p in PEOPLE:
            A[p] += alloc[p]
            U = max(0.0, E_prev[p] - A[p])
            O[p] = min(O[p] + R * U, (K - 1) * E[p])
    return {p: (A[p] / E[p], max(0.0, E[p] + O[p] - A[p]) / E[p]) for p in PEOPLE}


def single_row_tariff() -> None:
    print("Paid / documented effort for work fully unpaid until paid in full after n years")
    print("n (years)      1     2     5     9    never")
    cont = [min(CONTAINER_MAX, CONTAINER_START + CONTAINER_GROWTH * 12 * n) / CONTAINER_START for n in (1, 2, 5, 9)]
    opt2 = [min(K, 1 + R * (n - 1)) for n in (1, 2, 5, 9)]
    print("containers  " + " ".join(f"{x:5.2f}" for x in cont) + "    0")
    print("option 2    " + " ".join(f"{x:5.2f}" for x in opt2) + "    0")
    profiles = {
        "Doing well": (0.6, 0.2, 0.0, 0.2),
        "Typical early start-up": (0.2, 0.2, 0.2, 0.4),
        "High risk": (0.1, 0.1, 0.1, 0.7),
    }
    print("\nExpected paid / documented (paid by yr 2 / in yr 5 / in yr 9 / never)")
    for name, (p2, p5, p9, _) in profiles.items():
        ev_c = p2 * cont[1] + p5 * cont[2] + p9 * cont[3]
        ev_o = p2 * opt2[1] + p5 * opt2[2] + p9 * opt2[3]
        print(f"  {name:24s} containers {ev_c:4.2f}   option 2 {ev_o:4.2f}")


def main() -> None:
    single_row_tariff()
    for pname, fn in POOLS.items():
        print(f"\n=== Pool: {pname}; after {YEARS} years: paid / effort, still open ceiling / effort ===")
        res = {
            "option 2": run_option2(fn),
            "containers LIFO": run_containers(fn, "lifo"),
            "containers FIFO": run_containers(fn, "fifo"),
        }
        print(f"{'contributor':26s}" + "".join(f"{m:>26s}" for m in res))
        for p in PEOPLE:
            print(f"{p:26s}" + "".join(f"{res[m][p][0]:>12.2f} paid {res[m][p][1]:>5.2f} open" for m in res))


if __name__ == "__main__":
    main()
