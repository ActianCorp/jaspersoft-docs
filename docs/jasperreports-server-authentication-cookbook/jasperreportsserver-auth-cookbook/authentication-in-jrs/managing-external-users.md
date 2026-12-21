---
title: "Managing External Users"
---

# <a id="default_2597648658_1013738"></a>Managing External Users

The following table describes the impact on JasperReports Server when managing users in the external authority:

| Action in External<br>Authority | Impact on JasperReports Server |
| --- | --- |
| Creating a new user | JasperReports Server automatically creates the new external user account when the user first accesses the server. As long as the user relies on existing roles in an existing organization, no server changes are required. If the user is associated with new roles, see [Managing External Role Definitions](managing-external-role-definitions.md#default_2597648658_1013684). |
| Updating a password | JasperReports Server doesn't store the passwords of external users, and is not affected by changes to user passwords or policies on the external authority. |
| Updating personal information | With the default mapping of external users, only the login name is stored in an external user account. If you configure role mapping based on personal information in the external user entry, you need to account for any possible change in the content or structure of the external authority. For example, if a role is based on a user’s `department` attribute, make sure the user can't modify this attribute in the external authority. Otherwise, the user could inadvertently or maliciously change his or her roles within JasperReports Server. |
| Changing group or role membership | Described in [Managing External Role Definitions](managing-external-role-definitions.md#default_2597648658_1013684). |
| Changing organization membership | When organizations represent departments within a company, a user may change organizations, as mapped from the external authority. From JasperReports Server’s point of view, this is the same as deleting a user in the old organization and creating a user in another organization. |
| Disabling or deleting a user | When the user can no longer authenticate with the external authority, he can’t access JasperReports Server. Even though the external user account remains in the internal database, it can't be used for logging in. The defunct user account has no impact on the server; you can safely delete it.<br>An external user can be disabled in JasperReports Server. |
