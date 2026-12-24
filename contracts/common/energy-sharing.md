# Energy sharing: window, rounding and erasure

One place for the rules that § 42b EnWG (Gemeinschaftliche Gebäudeversorgung) and
§ 42c EnWG (Energy Sharing) allocation follows across the stack. `metering`
implements the arithmetic, meterstore holds the series and the erasure mapping, and
mako's edmd and billingd call them; each links here instead of restating the rules.

## The window

1. **An allocation is asked for a half-open instant window** `[from, until)` whose ends
   are quarter-hour boundaries of the electricity day. A window that is not aligned is
   refused, not rounded. Field names are the implementation's: edmd calls the
   exclusive end `to`.
2. **A billing period is a date period** (inclusive, Europe/Berlin) turned into that
   window by the calendar (`metering`'s `period.range()`), never by adding 24 hours
   per day: DST days have 92 and 100 quarters.
3. **Every quarter in the window needs a billable observation** for the plant and for
   every participant, in the direction the contract needs. A missing one is refused
   with the MaLo, MeLo, direction and quarter it concerns. Nothing is estimated
   inside a sharing allocation.
4. **One agreement, roster and key, holds for the whole window.** If the roster changes
   inside it, the request is refused and names the change, so the caller splits the
   window at that date.
5. **A result is bound to what was asked**: the community (the plant's MeLo), the
   participant's MaLo, and both window ends. A caller checks all of them on the reply,
   never only the number of quarters: two adjacent periods can have the same count.
6. **The caller knows the community from its own records, never from the reply.** The
   participant's sharing contract names the plant's MeLo; the caller asks with the
   MaLo, that community and the window, and compares each on the reply. (billingd
   reads the community from the contract it bills; asking with the MaLo and dates
   alone cannot detect a reply for the wrong community.)

## The arithmetic and its rounding

Per quarter, as `metering::allocation::community` documents it:

```text
pool          = max(0, generation)
allocated_i   = min(max(0, consumption_i), nominal_share_i)
residual      = pool − Σ allocated_i          (reported, never dropped)
```

- **Negative values are clamped to zero for that quarter**, and the row says so
  (`clamped()`).
- **A derived share is truncated toward zero at six decimal places, never
  rounded half.** It applies to the proportional and equal keys, and to every
  quantity a cascading key offers. A constant key multiplies the pool by its
  agreed factor exactly (the factor has at most six places, UTILTS ZG6). The
  caller names the policy on every call; `metering` has no default:
  - `QUANTITY`, the stack's choice: pool × weight ÷ Σ weight, cut once to six
    places, then capped at consumption.
  - `FRACTION`: cut the fraction to six places, then multiply by the pool with
    no second cut. Use it only where the agreed Berechnungsformel (UTILTS) says
    so.
- **What truncation removes goes to the residual**, so `Σ allocated + residual
  == pool` holds exactly in every quarter. § 42b Abs. 5's cap (the smaller of
  generation and total consumption) follows from the per-participant cap.
- **Window totals come from `metering`**, not from the caller. An `Allocation`
  carries the window, the policy, the rows and the exact totals (per
  participant: consumption, allocated, net grid draw; for the plant:
  generation, pool, allocated, residual). A total that a `Decimal` cannot hold
  is `AllocationError::TotalOverflow` naming the plant or the participant;
  callers return it as `sharing_total_unrepresentable`. A stored `Allocation`
  holds no totals; reading it recomputes them.
- **Missing evidence** is `AllocationError::Unavailable`, with the plant or the
  MeLo and the quarter. The caller adds the MaLo and direction it bound to that
  series; `metering` does not check direction. A billable Ersatzwert from
  validation counts as evidence; nothing is estimated inside the allocation.
- **Allocated energy is never negative.** A reply with a negative allocated,
  consumption, pool or residual quantity is refused, not billed.
- **Money is rounded once, on the bill.** A rated line carries the exact allocated
  quantity times the price (`rated-charge@1`, before invoice rounding). A sharing
  credit is a negative amount: the line's `quantity` is the allocated energy negated
  and its `unit_price` is not negative (EN 16931 BR-27), as in
  `rated-charge@1.example.json`.

## After erasure

Erasure under Art. 17 GDPR removes the link between a person and a series (meterstore
deletes the pseudonym mapping; the quantities stay, anonymous). For a sharing
community that has consequences for everyone else in it:

1. **The erased participant's rule is removed, and so is their weight or fraction in
   every peer's key.**
2. **For every date the erased participant was in the roster, up to today, the peers'
   rosters are marked unavailable.** Their shares for those dates depended on the erased
   participant and cannot be recomputed without them.
3. **A request that overlaps an unavailable date is refused** with
   `sharing_roster_unavailable`. It is never answered with the shrunken roster: that
   would silently give every remaining participant a larger share of the past.
4. **An issued invoice is reproduced from its recorded evidence** (the billed
   quantities and their evidence digest), not recalculated. Erasure does not reopen
   it.
5. **A newly recorded agreement for those dates supports a fresh calculation**, which
   is a new calculation with its own evidence, not a correction of the issued one.
6. **Callers forward the structured refusal**, its code and fields, instead of a
   generic error, so an operator can tell missing evidence from a roster change that
   splitting the window resolves.

## Refusal codes

| Code | Meaning | Fields |
|---|---|---|
| `sharing_window_unaligned` | a window end is not a quarter-hour boundary | `from`, `until` |
| `sharing_quarter_unavailable` | a quarter has no billable observation | `malo_id`, `melo_id`, `direction`, `interval_from` |
| `sharing_roster_changes` | the roster changes inside the window | `community_id`, `virtual_malo_id`, `valid_from`, `valid_to` |
| `sharing_roster_unavailable` | the window overlaps dates made unavailable by an erasure | `community_id` |
| `sharing_total_unrepresentable` | a period total exceeds the decimal range | `community_id`, `malo_id` |

`sharing_total_unrepresentable` maps metering's `TotalOverflow`.

## Conformance

[`tests/fixtures/sharing/month.json`](https://github.com/hupe1980/metering/blob/main/tests/fixtures/sharing/month.json)
in metering is the shared test case: October 2026 and March 2027, two plants, surplus, residual supply, rounding, a
23- and a 25-hour day and one correction. An implementation conforms when it computes every value in that file.
