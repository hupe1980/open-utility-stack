# Correlating market messages

Conventions REF-7: **an inbound market message is matched to its transaction by the
full reference tuple, never by a MaLo, a MeLo or a document number alone.**

## The tuple

| Part | Where it comes from | Why it is needed |
|---|---|---|
| `document` | the BGM document number of the original message | identifies the message being answered |
| `transaction` | the transaction number of the original (the CNI or IDE segment, as the message type puts it); absent for REQOTE, QUOTES, ORDERS and ORDRSP (check ids 35xxx, 15xxx, 17xxx, 19xxx), which have no such segment: an ORDRSP answers the ORDERS document number in `SG1 RFF+ON` (ORDERS MIG 1.4c; ORDRSP AHB 1.1b § 4.3.1), a QUOTES the REQOTE document number in `SG1 RFF+AAV` (REQOTE 1.2 and QUOTES 1.1a, ch. 4.3). Never put the UNH number there: it changes on retransmission (rule 3) | one interchange carries several transactions |
| `sender`, `receiver` | the market partner ids (13 digits) and their roles | numbers are unique per sender only; the same number arrives from different partners |
| `direction` | `inbound` or `outbound`, seen from the system that stores it | a party is both sender and receiver of the same transaction kind |
| `pruefidentifikator` | the EDI@Energy check id, where the type has one | the same reference can be reused across process steps |

`MarketReference` in [reference.schema.json](reference.schema.json) is the
machine-readable form. Store it with every transaction and expose it in every view
that offers an answer.

## Rules

1. **A location is not a key.** A MaLo or MeLo can have several processes in flight at
   once: two announcements for one Messlokation, a supplier switch beside a device
   change. An answer command that names only the location cannot choose between them,
   so it is refused and names the open transactions.
2. **An answer that matches no open transaction, or several, changes no state.** The
   transaction stays open and visible with the inputs that did not match, for an
   operator to resolve.
3. **Transport identity is not business identity.** The interchange (UNB) and message
   (UNH) references identify a delivery. A new UNH carrying the same business content
   still needs its own CONTRL and APERAK, and must not reset the first answer
   deadline. A duplicate delivery of the same UNH is deduplicated on the transport
   key, not on the tuple.
4. **Echo exactly what arrived.** A reply copies the references it answers as received,
   including sequence-scoped ones (an `RFF+AUU` inside a MaBiS list), never a
   normalised or re-derived version.
5. **Whether an answer is owed is part of the state**: owed, expected, informational
   copy, or unknown context. These are four distinct values, never one null.

## Where this comes from

mako's field reports on 21029 (wMSB announcements): a MeLo-only answer command could
not select between concurrent announcements, and a role-only projection lost who owed
the answer. The rule holds for every EDIFACT and API-Webdienste exchange in the stack.
