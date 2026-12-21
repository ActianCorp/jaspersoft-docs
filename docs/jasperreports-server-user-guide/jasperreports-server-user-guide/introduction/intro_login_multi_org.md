---
title: "Logging into a Server with Multiple Organizations"
---

# <a id="introduction_2172476893_1056713"></a>Logging into a Server with Multiple Organizations

If the administrator has configured your server to use the multi-tenancy feature, it supports multiple organizations. Each organization has its own private area for storing files and resources. The default Login dialog for a multi-tenant server has an additional field: **Organization**. The left side of [Login Methods for Multiple Organizations](#introduction_2172476893_1061624) shows this field. Enter the ID or alias of your organization. For example, enter the ID of the default organization: `organization_1`.

You don’t have to enter the organization ID each time you log in. The first time you log in, include the organization ID in your login URL, as shown on the right side of [Login Methods for Multiple Organizations](#introduction_2172476893_1061624). Bookmark the URL and use it for subsequent logins. The **Organization** field does not appear in the dialog when you specify it in the URL.

<figure markdown="span">
  ![](../../assets/content/resources/images/js-Login-organization_1.png)
  ![](../../assets/content/resources/images/js-Login-default.png)
  <figcaption markdown="span">*Figure 2:* <a id="introduction_2172476893_1061624"></a>Login Methods for Multiple Organizations</figcaption>
</figure>

The superuser account does not specify an organization because it is the system-wide administrator. If the **Organization** field appears in the Login dialog when you log in as a superuser, leave it blank. If you try to log in as a superuser with an orgID in the URL, the server returns an error.
