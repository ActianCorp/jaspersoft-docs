---
title: "Requesting Raw Parameter Values"
---

# Requesting Raw Parameter Values

After returning from the drill down report, you can restore the input control values applied to the main report. Using the following method, you can request raw parameter values.

<table markdown="1">
<tr>
<td markdown="span">Method</td>
<td colspan="3" markdown="span">URL</td>
</tr>
<tr>
<td markdown="span">GET</td>
<td colspan="3" markdown="span">http://&lt;host>:&lt;port>/jasperserver\[-pro\]**/rest_v2/reportExecutions**/requestID/**rawParameterValues**</td>
</tr>
<tr>
<td colspan="2" markdown="span">Media-Type</td>
<td colspan="2" markdown="span">Content</td>
</tr>
<tr>
<td colspan="2" markdown="span">`application/json`</td>
<td colspan="2" markdown="span"><code>&#123;</code><br><code>"someParameterName"&#58;&#91;"someValue"&#93;,<br>"someAnotherParameterName"&#58;&#91;"anotherValue1","anotherValue2"&#93;<br>&#125;</code></td>
</tr>
<tr>
<td colspan="3" markdown="span">Return Value on Success</td>
<td markdown="span">Typical Return Values on Failure</td>
</tr>
<tr>
<td colspan="3" markdown="span">200 OK: The content contains the value as shown above.</td>
<td markdown="span">404 Not Found: When the request ID specified in the request does not exist.</td>
</tr>
</table>
