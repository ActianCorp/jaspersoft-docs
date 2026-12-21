# Operators in Ad Hoc Views

Ad Hoc views support the following operators in calculated fields. Operators are evaluated in the order they are shown in the table:

| Operator | Syntax | Description |
|---|---|---|
| multiply, divide | i \* j / k | Arithmetic operators for numeric types only. |
| percent | i % j | Calculates i as a percent of j; numeric types only. |
| add, subtract | i + j - k | Arithmetic operators for numeric types only. |
| equal | i == j | Comparison operators for string, numeric, and date types. |
| not equal | i != j |   |
| less than | i &lt; j | Comparison operators for numeric and date types only. |
| less than or equal | i &lt;= j |   |
| greater than | i &gt; j |   |
| greater than or equal | i &gt;= j |   |
| IN *set* | i IN <code>(&#x27;apples&#x27;,&#x27;oranges&#x27;)</code> | Sets can be of any type. |
| IN *range* | i IN (j:k) | Ranges must be numeric or date types. |
| NOT | <code>NOT( i )</code> | Boolean operators. Parentheses are required for <code>NOT</code>. |
| AND | i AND j AND k |   |
| OR | i OR j OR k |   |
| parentheses | <code>()</code> | Used for grouping. |

!!! note
    When dates are used in comparisons or IF functions, they must be the same type, (date only, date/time, or time only). Make sure to use the correct modifier (d, ts, t) when using date constants in comparisons.

!!! note
    The following reserved words cannot be used as field names: AND, And, and, IN, In, in, NOT, Not, not, OR, Or, or. Names containing these strings, such as "Not Available", can be used.
