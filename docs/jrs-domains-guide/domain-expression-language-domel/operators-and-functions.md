# Operators and Functions

DomEL provides the following operators, listed in order of precedence. Operators higher in this list are evaluated before operators lower in the list:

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

DomEL also defines the following operations as functions.

| Function | Syntax | Description |
|---|---|---|
| startsWith | <code>startsWith(i, &#x27;prefix&#x27;)</code> | Comparison operators for strings. |
| endsWith | <code>endsWith(j, &#x27;suffix&#x27;)</code> |   |
| contains | <code>contains(k, &#x27;substring&#x27;)</code> |   |
| concat | <code>concat(i, &#x27; and &#x27;, j, ...)</code> | Returns the string of all parameters concatenated. |

Additional functions are supported in Ad Hoc views.
