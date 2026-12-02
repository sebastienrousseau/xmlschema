<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# FAQ

## Why does an unsupported construct get skipped rather than rejected?

Because a schema using one construct this crate lacks would otherwise
be unusable in full. Skipping means the surrounding rules still apply,
so a schema with an `xs:all` block validates everything else
correctly.

The cost is that a document can be reported valid when a construct
that was skipped would have rejected it. **Validation is incomplete,
not wrong** — and the distinction matters, so check
[the capability table](../README.md#capabilities-at-a-glance) before relying on a pass.

## Why is `xs:pattern` a hand-written engine?

Because XSD's regular expression dialect is not PCRE and not Rust's
`regex`. It has different anchoring semantics — the whole value must
match — its own character-class escapes, and Unicode block and category
escapes that neither crate spells the same way.

Using a general-purpose engine would mean translating one dialect into
another and being subtly wrong at the edges. The engine is a few
hundred lines and does exactly what the specification says.

## Is a schema reusable across documents?

Yes, and that is the intended shape. `parse_schema` is the expensive
half; `validate` is the half you repeat. A `Schema` is immutable after
parsing.

## Does it fetch schemas over the network?

No. `parse_schema` takes the schema's *text*. There is no code that
opens a file or a socket. `parse_schema_with` resolves imports and
includes through the `SchemaSource` supplied by the caller; `parse_schema`
uses `NoSchemas` and reports unresolved constructs as unenforceable.

## What does a path like `/order/line[1]/qty` mean?

The `qty` child of the first `line` child of `order`. It is positional
so that it identifies one element and not a set — which is what you
need when the message is "this one is wrong".

## Does it validate the schema itself?

Partly. It rejects a schema that is not well-formed XML, reports what
it cannot understand, and enforces the structural rules XSD imposes on
schemas themselves — where `xs:annotation` may appear, which children
are mutually exclusive, that two element declarations of one name must
agree on their type, that a facet's value must belong to the type it
narrows, and that a restriction's content model must be a valid
restriction of its base.

It does not validate a schema against the full XSD
schema-for-schemas, which would be a second validator.

## How is this tested?

248 tests over schema parsing, every built-in type, every facet, the
pattern engine, the validator and the derivation relation. The XML
underneath carries the W3C XML conformance suite — 2,557 of 2,557
decided tests, zero panics.

**And the W3C XML Schema Test Suite**, `xsts-2007-06-20`, pinned by
SHA-256: **39,420 tests**, of which 96.1% of the decided ones pass,
with zero panics. This was the main gap in the crate's verification
until 0.0.6, and closing it is most of what 0.0.6 is.

A pass rate over that suite is only worth reporting because of how it
is counted. This crate implements a subset of XSD and skips what it
does not understand — and a schema whose constraints were all skipped
accepts every document, so agreeing with a test proves nothing. **A
test counts as a pass only when the schema is enforced in full.** On
the first run, 20,682 tests would otherwise have counted as passes
with nothing checked; that figure is published alongside the rate, in
[TESTING.md](TESTING.md).
