---
title: "Operators and Functions"
---

# <a id="top"></a>Operators and Functions

DomEL provides the following operators, listed in order of precedence. Operators higher in this list are evaluated before operators lower in the list:

<table markdown="1">
<tr>
<td markdown="span">Operator</td>
<td markdown="span">Syntax</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">multiply, divide</td>
<td markdown="span">`i * j / k`</td>
<td markdown="span">Arithmetic operators for numeric types only.</td>
</tr>
<tr>
<td markdown="span">percent</td>
<td markdown="span">`i % j`</td>
<td markdown="span">Calculates i as a percent of j; numeric types only.</td>
</tr>
<tr>
<td markdown="span">add, subtract</td>
<td markdown="span">`i + j - k`</td>
<td markdown="span">Arithmetic operators for numeric types only.</td>
</tr>
<tr>
<td markdown="span">equal</td>
<td markdown="span">`i == j`</td>
<td rowspan="2" markdown="span">Comparison operators for string, numeric, and date types.</td>
</tr>
<tr>
<td markdown="span">not equal</td>
<td markdown="span">`i != j`</td>
</tr>
<tr>
<td markdown="span">less than</td>
<td markdown="span">`i < j`</td>
<td rowspan="4" markdown="span">Comparison operators for numeric and date types only.</td>
</tr>
<tr>
<td markdown="span">less than or equal</td>
<td markdown="span">`i <= j`</td>
</tr>
<tr>
<td markdown="span">greater than</td>
<td markdown="span">`i > j`</td>
</tr>
<tr>
<td markdown="span">greater than or equal</td>
<td markdown="span">`i >= j`</td>
</tr>
<tr>
<td markdown="span">IN *set*</td>
<td markdown="span">`i IN ('apples','oranges')`</td>
<td markdown="span">Sets can be of any type.</td>
</tr>
<tr>
<td markdown="span">IN *range*</td>
<td markdown="span">`i IN (j:k)`</td>
<td markdown="span">Ranges must be numeric or date types.</td>
</tr>
<tr>
<td markdown="span">NOT</td>
<td markdown="span">`NOT( i )`</td>
<td rowspan="3" markdown="span">Boolean operators. Parentheses are required for `NOT`.</td>
</tr>
<tr>
<td markdown="span">AND</td>
<td markdown="span">`i AND j AND k`</td>
</tr>
<tr>
<td markdown="span">OR</td>
<td markdown="span">`i OR j OR k`</td>
</tr>
<tr>
<td markdown="span">parentheses</td>
<td markdown="span">`()`</td>
<td markdown="span">Used for grouping.</td>
</tr>
</table>

DomEL also defines the following operations as functions.

<table markdown="1">
<tr>
<td markdown="span">Function</td>
<td markdown="span">Syntax</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">startsWith</td>
<td markdown="span">`startsWith(i, 'prefix')`</td>
<td rowspan="3" markdown="span">Comparison operators for strings.</td>
</tr>
<tr>
<td markdown="span">endsWith</td>
<td markdown="span">`endsWith(j, 'suffix')`</td>
</tr>
<tr>
<td markdown="span">contains</td>
<td markdown="span">`contains(k, 'substring')`</td>
</tr>
<tr>
<td markdown="span">concat</td>
<td markdown="span">`concat(i, ' and ', j, ...)`</td>
<td markdown="span">Returns the string of all parameters concatenated.</td>
</tr>
</table>

Additional functions are supported in Ad Hoc views.
