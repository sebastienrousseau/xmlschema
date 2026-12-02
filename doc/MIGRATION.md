<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Migration

### From `xmllint --schema`

| `xmllint` | `xmlschema` |
|---|---|
| `xmllint --schema s.xsd --noout f.xml` | `validate(&parse(xml)?, &parse_schema(xsd)?)` |
| exit status | `report.is_valid()` |
| stderr text | `report.violations`, each with a path |
| `--schema` with `xs:import` | `parse_schema_with` and a caller-supplied `SchemaSource` |

The useful difference is that violations are data rather than a stream
of text to grep.

### From `libxml`'s `XmlSchemaValidationContext`

| `libxml` | `xmlschema` |
|---|---|
| `SchemaParserContext::from_buffer` | `parse_schema` |
| `SchemaValidationContext::validate_document` | `validate` |
| error callbacks | `report.violations` |
| a libxml2 C dependency | none |

`libxml2` implements XSD 1.0 completely and this crate does not — see
[the capability table](../README.md#capabilities-at-a-glance). If you need constructs reported as unenforceable by
`support::unsupported`, use a validator that implements those constructs.
