---
title: "Operators in Ad Hoc Views"
---

# Operators in Ad Hoc Views

Ad Hoc views support the following operators in calculated fields. Operators are evaluated in the order they are shown in the table:

<table markdown="1">
<tr>
<td markdown="span">Operator</td>
<td markdown="span">Syntax</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">multiply, divide</td>
<td markdown="span">i \* j / k</td>
<td markdown="span">Arithmetic operators for numeric types only.</td>
</tr>
<tr>
<td markdown="span">percent</td>
<td markdown="span">i % j</td>
<td markdown="span">Calculates i as a percent of j; numeric types only.</td>
</tr>
<tr>
<td markdown="span">add, subtract</td>
<td markdown="span">i + j - k</td>
<td markdown="span">Arithmetic operators for numeric types only.</td>
</tr>
<tr>
<td markdown="span">equal</td>
<td markdown="span">i == j</td>
<td rowspan="2" markdown="span">Comparison operators for string, numeric, and date types.</td>
</tr>
<tr>
<td markdown="span">not equal</td>
<td markdown="span">i != j</td>
</tr>
<tr>
<td markdown="span">less than</td>
<td markdown="span">i &lt; j</td>
<td rowspan="4" markdown="span">Comparison operators for numeric and date types only.</td>
</tr>
<tr>
<td markdown="span">less than or equal</td>
<td markdown="span">i &lt;= j</td>
</tr>
<tr>
<td markdown="span">greater than</td>
<td markdown="span">i > j</td>
</tr>
<tr>
<td markdown="span">greater than or equal</td>
<td markdown="span">i >= j</td>
</tr>
<tr>
<td markdown="span">IN *set*</td>
<td markdown="span">i IN `('apples','oranges')`</td>
<td markdown="span">Sets can be of any type.</td>
</tr>
<tr>
<td markdown="span">IN *range*</td>
<td markdown="span">i IN (j:k)</td>
<td markdown="span">Ranges must be numeric or date types.</td>
</tr>
<tr>
<td markdown="span">NOT</td>
<td markdown="span">`NOT( i )`</td>
<td rowspan="3" markdown="span">Boolean operators. Parentheses are required for `NOT`.</td>
</tr>
<tr>
<td markdown="span">AND</td>
<td markdown="span">i AND j AND k</td>
</tr>
<tr>
<td markdown="span">OR</td>
<td markdown="span">i OR j OR k</td>
</tr>
<tr>
<td markdown="span">parentheses</td>
<td markdown="span">`()`</td>
<td markdown="span">Used for grouping.</td>
</tr>
</table>

!!! note "Note"

    When dates are used in comparisons or IF functions, they must be the same type, (date only, date/time, or time only). Make sure to use the correct modifier (d, ts, t) when using date constants in comparisons.

!!! note "Note"

    The following reserved words cannot be used as field names: AND, And, and, IN, In, in, NOT, Not, not, OR, Or, or. Names containing these strings, such as "Not Available", can be used.
