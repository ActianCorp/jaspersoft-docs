---
title: "Configuring the User Session Timeout"
---

# Configuring the User Session Timeout

After a period of inactivity, JasperReports Server displays a pop-up notice that the user's session is about to timeout. This gives the user a chance to continue without being logged out.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">User Session Timeout</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`.../WEB-INF/web.xml`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td markdown="span">Value</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`<session-config>` <br>`<session-timeout>`</td>
<td markdown="span">`20` &lt;default></td>
<td markdown="span">Set the number of minutes that a user session can remain idle before an automatic log out. Setting to 0 (zero) prevents session timeouts.</td>
</tr>
</table>

Note that the session timeout also applies to how long a session remains in memory after a web service call finishes. If another web service call with the same credentials occurs within the timeout period, the server reuses the same session. If the timeout is too short for this case, you may have performance issues caused by a high load of web service calls.

If the timeout is too long, a session may stay active for a long time (even indefinitely with a timeout of 0). The risk of allowing long sessions is that the in-memory session is not updated with any role changes until the user logs out manually (ending the session) and logs in again (creating a session).
