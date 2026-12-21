---
title: "Field References"
---

# <a id="top"></a>Field References

DomEL expressions are stored in the Domain design and interpreted when the server prepares to run a query to retrieve data from the data source. Therefore, all references to field values in an expression are based on the `id` attributes defined in the Domain design. Field references have the following format, depending on where the expression appears:

<table markdown="1">
<tr>
<td markdown="span">Appears In</td>
<td markdown="span">Field Reference</td>
<td markdown="span">Explanation</td>
</tr>
<tr>
<td markdown="span">Derived table</td>
<td markdown="span">`table_id.field_name`</td>
<td markdown="span">The SQL query that defines a derived table can refer to any previously defined table or derived table in the Domain. Therefore, you must include the table ID.</td>
</tr>
<tr>
<td markdown="span">Join expression</td>
<td markdown="span">`table_id.field_name`</td>
<td markdown="span">Within a join expression, tables are given alias names that must be used.</td>
</tr>
<tr>
<td markdown="span">Calculated field on a table or derived table</td>
<td markdown="span">`field_name`</td>
<td markdown="span">Calculated fields can only appear on a table if they refer exclusively to fields of the table, in which case no table ID is needed. However, the table ID is not forbidden, and the Domain Designer sometimes includes it.</td>
</tr>
<tr>
<td markdown="span">Calculated field on a join tree</td>
<td markdown="span">`table_id.field_name`</td>
<td markdown="span">Calculated fields declared in join trees refer to fields prefixed with their table ID.</td>
</tr>
<tr>
<td markdown="span">Filter on a table or derived table</td>
<td markdown="span">`field_name`</td>
<td markdown="span">Filters that are evaluated within the table or derived table do not need the table ID.</td>
</tr>
<tr>
<td markdown="span">Filter on a join tree</td>
<td markdown="span">`table_id.field_name`</td>
<td markdown="span">Filters that refer to fields in separate tables of the join tree need to use the table ID on each field name.</td>
</tr>
<tr>
<td rowspan="2" markdown="span">Calculated field in an Ad Hoc view</td>
<td markdown="span">`"Field Label"`</td>
<td markdown="span">Calculated fields declared in Ad Hoc views can refer to fields using their item **Label** entered with double quotes (`"`). Item labels are created on the **Data Presentation** tab of the Domain Designer.</td>
</tr>
<tr>
<td markdown="span">`table_ID.field_name`</td>
<td markdown="span">Calculated fields declared in Ad Hoc views can refer to fields prefixed with their table ID.</td>
</tr>
</table>
