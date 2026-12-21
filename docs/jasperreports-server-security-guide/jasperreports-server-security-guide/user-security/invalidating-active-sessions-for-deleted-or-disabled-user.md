---
title: "Invalidating Active Sessions for Deleted User"
---

# Invalidating Active Sessions for Deleted User

After an administrator deletes a user, JasperReports Server automatically ends the active session. The system ends the user session when the user is deleted.

To handle session invalidation for such users, a custom filter `DeletedUserProcessingClusterFilter` , is implemented. This filter checks if the user exists, and based on the result, the session is either continued or invalidated. This filter is triggered only when the `user.exists.check.enabled` property is set to `true`.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Invalidate Active Session</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`js.config.properties`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td markdown="span">Value</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`user.exists.check.interval`</td>
<td markdown="span">`60000` &lt;default></td>
<td markdown="span">Set the time interval, in milliseconds, to check if the user exists.</td>
</tr>
<tr>
<td markdown="span">`user.exists.check.enabled` <br></td>
<td markdown="span">`true` or<br>`false`</td>
<td markdown="span">Based on the value provided in `user.exists.check.interval`, checks if the user is active or has been deleted by the admin.<br>• If set to `true`, the filter checks if the user is deleted and the user sessions are invalidated.<br>• If set to `false`, the filter is ignored.</td>
</tr>
</table>
