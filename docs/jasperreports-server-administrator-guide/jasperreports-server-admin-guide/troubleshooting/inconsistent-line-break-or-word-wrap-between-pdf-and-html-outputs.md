---
title: "Inconsistent Line Break Between PDF and HTML Outputs"
---

# Inconsistent Line Break Between PDF and HTML Outputs

When a user adds a font extension, runs the report and exports it to PDF, at times it is observed that the PDF and HTML outputs don't display text with the same line breaks.

To ensure consistent text display in PDF exports and HTML report preview, it's recommended to use font extensions for all text. This is because the system assumes the same font is available during both report generation and PDF creation.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Inconsistent Line Break Between PDF and HTML Outputs</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`WEB-INF/classes/jasperreports.properties`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td colspan="2" markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`net.sf.jasperreports.export.pdf.use.saved.line.breaks`</td>
<td colspan="2" markdown="span">Use the line breaks computed during report generation. Set the value to `true` to activate the fix.</td>
</tr>
</table>
