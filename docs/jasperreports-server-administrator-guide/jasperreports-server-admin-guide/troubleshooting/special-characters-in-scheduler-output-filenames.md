---
title: "Special Characters in Scheduler Output File Names"
---

# Special Characters in Scheduler Output File Names

In scheduler, special characters are not allowed in the output file names. When you use special characters in output file names, an error is displayed.

A new property `skip.filename.validation.unsupportedSymbols` in the `js.config.properties` file controls the validation of unsupported characters in the output file name. By default, this property is set to `false`. To bypass the validation process, to allow unsupported characters in the file name, this property should be set to `true`.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Control Validation of Unsupported Characters</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`jasperserver/buildomatic/conf_source/templates/js.config.properties`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td colspan="2" markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`skip.filename.validation.unsupportedSymbols`</td>
<td colspan="2" markdown="span">Validates unsupported characters in the file name. By default, the value is `false`.</td>
</tr>
</table>

!!! note "Note"

    Even when the `skip.filename.validation.unsupportedSymbols=false`, `#`, `%`, and `/` are excluded from validation as:

    - `#`: breaks into a new string
    - `/`: creates a sub-folder
    - `%`: expects a hexadecimal character
