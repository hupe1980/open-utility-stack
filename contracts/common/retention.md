# Retention after an erasure

What a role may keep when it answers `erasure@1` with `retained`, and until when, so every
role answers with the same `retained` entries. Art. 17(3)(b) GDPR lets a record stay while
a legal obligation requires it; this table names the obligations the stack's records fall
under. It is the stack's reading of German law as of 2026-11-30, not legal advice: a role
with other duties names its own norm.

**The period starts at the end of the calendar year in which the record was created**
(§ 147 Abs. 4 AO, § 257 Abs. 5 HGB), so `retained.until` is 31 December of that year plus
the period. A record from 2026 under the eight-year rule is kept until `2034-12-31`.

| Record | Examples in the stack | Norm | Period |
|---|---|---|---|
| Books and ledgers | the ledger (`doubleentry`), account statements | § 147 Abs. 1 Nr. 1, Abs. 3 AO; § 257 Abs. 1 Nr. 1, Abs. 4 HGB | 10 years |
| Accounting vouchers (Buchungsbelege) | `bill@1` and its EN 16931 invoice, `rated-charge@1` lines billed, `flex-order@1` and `flex-settlement@1`, the `flex-offer@1` an order accepted | § 147 Abs. 1 Nr. 4, Abs. 3 AO; § 257 Abs. 1 Nr. 4, Abs. 4 HGB | 8 years |
| Invoices | the issued invoice | § 14b Abs. 1 UStG | 8 years |
| Commercial letters (Handelsbriefe) | an order confirmation, a contract's acceptance | § 147 Abs. 1 Nr. 2–3 AO; § 257 Abs. 1 Nr. 2–3 HGB | 6 years |
| The erasure request and the answer | the `erasure@1` event a role acted on, kept sealed with its `Confirmation`, as proof it answered (Art. 5(2), Art. 17 GDPR) | Art. 5(2) GDPR; limitation of claims, § 195 BGB | 3 years |
| § 14a control evidence | the measure, its target and receipt (fms, ems) | BK6-22-300 Anlage 1 Ziffer 7.3 | 2 years after each measure |

- **Eight years since 2025.** The Viertes Bürokratieentlastungsgesetz cut the period for
  accounting vouchers and invoices from ten to eight years from 2025; the financial
  sector keeps ten. For records created before 2025, check the transition rule before
  relying on eight years (the sources describe it differently).
- **Longer while a tax assessment is open** (§ 147 Abs. 3 Satz 5 AO): a role that knows
  of one says so in `retained.basis`.
- **Only what the norm needs.** A voucher keeps the amounts, dates and references that
  make it a voucher; contact data, notes and anything else go. An offer that no order
  accepted is no voucher and is erased.
- **Not stated by the stack yet:** Redispatch 2.0 records (TR-ID, Abruf evidence). A role
  that keeps them names its norm itself.

**Sources:** [§ 147 AO](https://www.gesetze-im-internet.de/ao_1977/__147.html),
[§ 257 HGB](https://www.gesetze-im-internet.de/hgb/__257.html),
[§ 14b UStG](https://www.gesetze-im-internet.de/ustg_1980/__14b.html); the reduction to
eight years as the chambers of commerce describe it, for example
[IHK Konstanz](https://www.ihk.de/konstanz/recht-und-steuern/steuer-und-finanzpolitik/finverwal/aufbewahrung-von-geschaeftsunterlagen-1672476).
