# ADR — Forbidden features for every contribution row; no internal market; no offshore wrapper

- **Date:** 2026-12-15
- **Status:** Accepted (design).
- **Amends:** the binding constraints in the [path map](../../token-system-design/README.md#binding-constraints-all-paths) (adds the list); the [annex terms](../../token-system-design/paths/option-2-contingent-fee/annex-terms.md) section F (refers to the list).
- **Changes the status of:** the off-chain redemption-window variant of the [transferable AMM token](../log/2026-11-20_amm-p-token-with-buyback-ratchet.md), from "open (sketch)" to **not pursued**.
- **Confirms:** the offshore DAO wrapper as a dead end ([dead-ends index](../../token-system-design/dead-ends/README.md)).

## Context

The [2026-12-15 Web3 research](../log/2026-12-15_web3-answers-to-five-token-problems.md) found that almost every failure it studied came from three features: units that can be sold, a price set by trading, and cheap identities. Taxed-on-receipt tokens, governance takeovers, curve collapses and closed internal markets (Triodos 2021) all trace back to them. The design already avoids them, but the rules are spread over many notes. A later change (a move on-chain, a token sale, a buyback window) could add one back without anyone noticing. Each of those features would also pull the tax point forward to the grant.

## Decision

1. **A contribution row may never have any of these features:**
   1. **Transferable.** It cannot be sold, pledged or given. The only exceptions are transfer to treasury, on death, or to a successor vehicle of the same beneficial owner.
   2. **On a ledger outside the CV.** No blockchain, no wallet, no token. The register is an off-chain record kept by the CV.
   3. **A price.** No euro value per unit, no token sale, no order book, no matching of buyers and sellers, no buyback at a formula price before the pool pays.
   4. **A fixed euro value or a guaranteed floor.** The ceiling is a cap on future invoices, not a value. No minimum payout, and no fixed payment date.
   5. **An account the holder can draw on.** Nothing is booked to a current account, and the ceiling is never booked as a liability of the CV or a receivable of the contributor, before the board opens a pool.
   6. **The form of a share right.** No option, warrant, conversion right or promise of shares.
   7. **Return language.** No interest, yield, return or multiple in any public document. The existing word list of the annex applies.
2. **No internal market.** Money comes back only through the yearly pool and, for governance shares, through the CV withdrawal right at €1. There is no internal market, no member-to-member transfer and no redemption window.
3. **No offshore wrapper.** Profit distribution and IP stay in the Belgian CV, or in a Belgian foundation if a steward for open IP is ever needed. No Marshall Islands DAO LLC, Wyoming DUNA, Cayman or Swiss foundation.

## Consequences

- One page to check any later proposal against. A proposal that adds a forbidden feature needs a new ADR that names the feature and accepts its consequences (tax at grant, MiCA or prospectus rules).
- The list goes into the annex (section F) and into the DVB file, so the facts filed and the facts operated stay the same.
- Contributors cannot get cash before the pool pays. That is the price of keeping the tax point at payment.
