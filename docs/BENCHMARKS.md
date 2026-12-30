<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Benchmarks

```bash
cargo bench --bench schema     # parsing an .xsd into the model
cargo bench --bench validate   # validating documents against it
cargo bench --bench pattern    # the `xs:pattern` engine
```

Three benchmarks, split because they answer different questions.
Parsing a schema is the expensive half and happens once; validating is
the cheap half and repeats. The pattern engine is separate because it
is a regex implementation of its own, in XSD's dialect rather than
PCRE's.

No absolute figures are published here. The same benchmarks on this
machine returned confidence intervals spanning 566–906 µs for a single
case — a spread wider than most changes worth measuring — because the
machine was busy. A figure without its conditions is not a
measurement. See
[oxml's BENCHMARKS.md](https://github.com/sebastienrousseau/oxml/blob/main/docs/BENCHMARKS.md)
for the method and what a published number has to carry.
