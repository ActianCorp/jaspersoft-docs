---
title: "LDAP Authentication"
---

# <a id="ldap_2113648490_1010107"></a>LDAP Authentication

Lightweight Directory Access Protocol (LDAP) is one of the most popular architectures for enterprise directories. By centralizing all user management in an LDAP directory, applications across the enterprise can share the same user database, and administrators don't need to duplicate user accounts.

This chapter shows how JasperReports Server can be configured to perform external authentication with LDAP. As part of the authentication process, JasperReports Server also synchronizes the external user information, such as roles and organization ID, between LDAP and the JasperReports Server internal database.

LDAP authentication does not provide single sign-on (SSO) functionality. You must implement that separately and configure it for use within JasperReports Server. Enabling SSO with LDAP is beyond the scope of this guide. For more information, see [Advanced Topics](../advanced-topics/advanced-topics.md#custom_1971796646_1010107).

This chapter assumes you're familiar with LDAP servers and the structure of the data they contain, in particular the format of distinguished names (DNs) and relative distinguished names (RDNs) that create structure and identify entries in LDAP. For more information about LDAP in Spring Security, see the LDAP sample in the [Spring Security reference documentation](https://docs.spring.io/spring-security/reference/6.5/index.html) for 6.5.

This chapter contains the following sections:

- [Overview of External LDAP Authentication](ldap-authentication-steps.md#ldap_2113648490_1010335)
- [Configuring JasperReports Server for LDAP Authentication](configuring-jrs-for-ldap.md#ldap_2113648490_1036115)
- [Overview of LDAP Beans](ldap-beans.md#ldap_2113648490_1036982)
- [Setting the LDAP Connection Parameters](ldap-setting-connection-parameters.md#ldap_2113648490_1040402)
- [Performing LDAP User Search](ldap-user-search.md#ldap_2113648490_1014153)
- [Mapping the User Roles](ldap-user-role-mapping.md#ldap_2113648490_1020816)
- [Mapping the User Organization](ldap-setting-user-organization.md#ldap_2113648490_1027562)
- [Mapping Roles to System Roles](ldap-mapping-system-roles.md#ldap_2113648490_1033094)
- [Setting Up Multiple Providers](multiple-providers.md#ldap_2113648490_1039902)
- [Troubleshooting LDAP Configurations](ldap-troubleshooting.md)
- [Adding a Custom Processor](ldap-custom.md)
- [Restarting JasperReports Server](ldap-jrs-restart.md)
