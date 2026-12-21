---
title: "Error When Opening Ad Hoc View With Bundles"
---

# Error When Opening Ad Hoc View With Bundles

When you are logged in as a superuser and you attempt to open the Ad Hoc View with bundles, **Can't find bundle** error is shown. Ideally the Ad Hoc View should open without any errors.

To fix this issue, the cache must be cleared before loading resource bundle.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Clearing the Cache Before Loading Resource Bundle</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`.../WEB-INF/js.config.properties`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td colspan="2" markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`adhoc.bundleCache.resetIfMissing`</td>
<td colspan="2" markdown="span">To clear the bundle cache if a resource cannot be found. By default, it is set to `false`<br>If a resource cannot be found, set `adhoc.bundleCache.resetIfMissing=true`</td>
</tr>
<tr>
<td markdown="span">`adhoc.bundleCache.forceClear`</td>
<td colspan="2" markdown="span">To clear the bundle cache. By default, it is set to `true`.<br>To clear the bundle cache, set `adhoc.bundleCache.forceClear=true`.</td>
</tr>
</table>
