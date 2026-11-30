# Common definitions

What every contract in the stack uses the same way. Profiles `$ref` the schemas here
by their `$id`; ports and events in member repositories copy the definitions or
reference them the same way.

| File | `$id` | Holds |
|---|---|---|
| [money.schema.json](money.schema.json) | `urn:open-utility-stack:common:money:1` | `Money`, `Rate` |
| [time.schema.json](time.schema.json) | `urn:open-utility-stack:common:time:1` | `Instant`, `Date`, `Zone`, `LocalTime`, `ZonedDate`, `DatePeriod`, `Window` |
| [reference.schema.json](reference.schema.json) | `urn:open-utility-stack:common:reference:1` | `ClientReference`, `Reason`, `MarketParty`, `MarketReference` |
| [flex.schema.json](flex.schema.json) | `urn:open-utility-stack:common:flex:1` | `Watts`, `EntityAddress`, `MessageId`, `Market`, `Span`, `PowerIsp`, `Baseline`, `Factor` |
| [market-correlation.md](market-correlation.md) | — | how an inbound market message finds its transaction |
| [energy-sharing.md](energy-sharing.md) | — | the window, rounding and after-erasure rules of § 42b and § 42c EnWG allocation |
| [digest.md](digest.md) | — | one digest for every document: RFC 8785, SHA-256, `sha256:<hex>` |
| [retention.md](retention.md) | — | what a role may keep after an erasure, under which norm, until when |

## Money

- **A decimal string, never a JSON number.** `{"currency": "EUR", "value": "-14.81481468", "scale": 8}`.
  A float cannot hold 0.1, and a JSON parser may read a number as one.
- **`scale` is the number of fractional digits in `value`, exactly.** A probe checks it;
  the schema alone cannot.
- **Negative is a credit to the customer**, positive a charge. There is no separate
  debit/credit flag.
- **Full precision until the document.** Lines carry the exact product of quantity and
  price. Rounding to the currency's minor unit happens once, on the bill (EN 16931:
  line net amounts, then totals), and the bill states whether amounts are net or gross.
- **Rates are fractions**: VAT 19 % is `"0.19"`. TMF and EN 16931 use percent; map at
  the edge.

## Time

- **Instants are UTC**, RFC 3339 ending in `Z`. An offset like `+01:00` is refused:
  two spellings of one instant break byte-for-byte comparison and digests.
- **Business dates are civil dates in a named zone**: `{"date": "2027-01-01", "zone": "Europe/Berlin"}`.
  A Lieferbeginn is a day, not an instant; converting it to midnight UTC moves it to
  the previous day in winter.
- **Date periods are inclusive at both ends** (a billing month is the 1st to the 31st).
  **Instant windows are half-open**: `from` inclusive, `until` exclusive, so adjacent
  windows neither overlap nor leave a gap.
- **The electricity day starts at 00:00 Europe/Berlin; the gas day at 06:00** (GaBi
  Gas). A day has 92, 96 or 100 quarter hours; never assume 96.
- **Local wall-clock times** (`HH:MM`) appear only together with a date and a zone,
  such as an appointment slot.

## References

- **`ClientReference`** is conventions REF-1: opaque, 1 to 128 printable ASCII
  characters, no space at either end, compared byte for byte, unique per
  authenticated sender. A digest such as `sha256:…` is a fine reference.
- **`Reason`** is a code a machine decides by plus a sentence a person reads. When the
  code comes from an outside list (an EBD answer code, an APERAK code), `codelist`
  names it.
- **`MarketReference`** is the tuple that identifies one market transaction. See
  [market-correlation.md](market-correlation.md).
