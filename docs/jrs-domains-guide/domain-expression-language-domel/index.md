# Domain Expression Language (DomEL)

A DomEL expression is a shorthand way of writing a complex query. Many components of a Domain need to compute values based on some expression involving constants, field values, and environment variables. The Domain Expression Language (DomEL) was created to fill this need. Currently, the following features in XML design files are expressed in DomEL:

- The `IN` clause for custom joins
- Calculated fields
- Filter expressions in Domains and Domain topics (equivalent to `where` clauses)
- Server attribute values (see [Using Server Attributes in Design Files](../xml-design-file-reference/using-server-attributes-in-design-files.md))
- Row-level security (see [Securing Data in a Domain](../securing-data-in-a-domain/index.md))

When processing a report based on a Domain, the server interprets DomEL expressions to generate parts of the SQL expression that perform the desired query. Depending on the data policy, either the augmented SQL is passed to the data source, or the server performs a simpler query and applies the DomEL expressions to the full dataset in memory.

This chapter contains the following sections:

- Datatypes
- [Field References](field-references.md)
- [Operators and Functions](operators-and-functions.md)
- [SQL Functions](sql-functions.md)
- [The groovy() Function](sql-functions.md)
- [Complex Expressions](sql-functions.md)
- [Return Types](return-types.md)

## Datatypes

The following simple datatypes may be declared as constants, used in expressions, and returned as values:

| Simple Type | Description | Example of Constant |
|---|---|---|
| boolean | Expressions such as comparison operators return boolean values, but <code>true</code> and <code>false</code> constants are undefined and cannot be used. | none |
| integer | Whole numbers. | <code>123</code> or <code>-</code><code>123</code> |
| decimal | Floating point numbers. Decimal separator must be a period (<code>.</code>); other separators such as comma (<code>,</code>) are not supported. | <code>123.45</code> or <code>-123.45</code> |
| string | Character string entered with single quotes (<code>&#x27;</code>); double quotes (<code>&quot;</code>) are not supported. | 'hello world' |
| date | ANSI standard date. | <code>d&#x27;2009-03-31&#x27;</code> or<br><code>Date(&#x27;2009-03-31&#x27;)</code> |
| timestamp | ANSI standard date and time. | <code>ts&#x27;2009-03-31</code> 23:59:59<code>&#x27;</code> or<br>TimeStamp('2009-03-31 23:59:59') |

The composite datatypes, shown in the following table, may be declared as constants and used with the `in` *set* or `in` *range* operator. The values in these composite types are not necessarily constant, they could be determined by field values.

| Composite Type | Description | Example |
|---|---|---|
| set | Contains any number of any simple type above. | <code>(1, 2, 3)(&#x27;apples&#x27;,&#x27;oranges&#x27;)</code> <br> |
| range | Inclusive range applicable to numbers and dates, including fields that are number or date types. | <code>(0:12)</code> or <code>(0.0:12.34)(d&#x27;2009-01-01&#x27;:d&#x27;2009-12-31&#x27;)(limit&#95;min:limit&#95;max)</code><br><br> |
