# Digests

One way to fingerprint a contract document, for the whole stack: a bill, a settlement, a
rating's evidence, a decision's evidence. Anyone can recompute it without the
producer's code.

```text
digest = "sha256:" + lowercase hex( SHA-256( RFC 8785 canonical JSON of the document ) )
```

1. **Canonical form: RFC 8785 (JSON Canonicalization Scheme).** Keys sorted by UTF-16
   code units, no insignificant whitespace, strings escaped minimally. Implementations
   exist in most languages; `jq -cS` is close but not identical, so use a JCS library.
2. **Integers and strings only.** Decimals are strings already (`common/money`); an
   integer must lie within ±2^53, where JCS's number form is exact. A document with a
   float is refused, not digested.
3. **Domain separation comes from the document.** Every profile document names itself
   (`"profile": "bill@1"`), so the same bytes can never be a valid document of two
   profiles. Evidence that is not a profile document is wrapped:
   `{"profile": "<producer>.<kind>@<version>", "content": …}`.
4. **The digest covers the whole document**, `extensions` included. A field that must
   not change the digest does not belong in the document.
5. **Written `sha256:<64 hex>`**, as `rating_evidence_digest` and `evidence_digest` are.
6. **Test vectors.** A profile that is digested ships an example and its digest in the
   catalogue (`digest = "sha256:…"`), and `check.py` recomputes it.

`flex-settlement@1`'s `settlement_digest` is this digest over the document without that
field; `flexibility`'s own `canon@1` stays internal to the crate. konto's bill
encoding (length-prefixed and domain-tagged) moves to it when `bill@1` is published, so
the stack has one digest, not two.
