---
title: "Invalidate Active Session for Deleted User"
---

# Invalidate Active Session for Deleted User

When a user logged into two browser tabs is deleted in one of the tabs and tries to perform any action in the other tab, the user is logged out of the system. This is because all the active sessions for the deleted user are invalidated.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Invalidate Active Session for Deleted User</td>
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
<td markdown="span">`user.exists.check.enabled`</td>
<td colspan="2" markdown="span">Enables the filter to check if the request is from a deleted user, and stop active sessions, if any. By default, the value is `true`.</td>
</tr>
<tr>
<td markdown="span">`user.exists.check.interval`</td>
<td colspan="2" markdown="span">Determines the time interval, in milliseconds, after which a check is performed to see if the user exists. By default, the value is `60000`.</td>
</tr>
</table>
