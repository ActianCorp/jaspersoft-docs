---
title: "Specifying userSearch Parameters"
---

# Specifying userSearch Parameters

Use the `userSearch` bean to find users if they don't match a simple pattern. In particular, if you're authenticating users for one or more organizations, it is likely user entries are in multiple branches of your directory.

To search for user entries, locate the helper bean `userSearch` in sample-applicationContext-externalAuth-LDAP\[-mt\].xml and specify the following information:

- An optional branch RDN where user entries are located. If not specified, the search includes your entire LDAP directory starting from the base DN of the LDAP URL specified in [Setting the LDAP Connection Parameters](ldap-setting-connection-parameters.md#ldap_2113648490_1040402).
- An LDAP filter expression to compare any attribute or combination of attributes with the login name. JasperReports Server substitutes the login name entered by the user for the `{0}` placeholder to perform the search.
- Whether or not the search should extend to all subtrees beneath the branch DN or, when no branch DN is specified, beneath the base DN.

|   |   |
| --- | --- |
| ![](../../assets/content/resources/images/note-icon-ns.png) | When you enter a location for user search, make sure to use only the relative DN. Do not include the base DN that you set up when creating the LDAP connection parameters. |

The following example shows the syntax of the bean’s constructor and property:

|   |
| --- |
| <code>&lt;bean id="userSearch" class="com.jaspersoft.jasperserver.api.security.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;externalAuth.wrappers.spring.ldap.JSFilterBasedLdapUserSearch"&gt;<br>&nbsp;&nbsp;&lt;constructor-arg index="0"&gt;&lt;value&gt;ou=users&lt;/value&gt;&lt;/constructor-arg&gt;<br>&nbsp;&nbsp;&lt;constructor-arg index="1"&gt;&lt;value&gt;&#40;uid=&#123;0&#125;&#41;&lt;/value&gt;&lt;/constructor-arg&gt;<br>&nbsp;&nbsp;&lt;constructor-arg index="2"&gt;&lt;ref bean="ldapContextSource" /&gt;&lt;/constructor-arg&gt;<br>&nbsp;&nbsp;&lt;property name="searchSubtree"&gt;&lt;value&gt;true&lt;/value&gt;&lt;/property&gt;<br>&lt;/bean&gt;</code> |

The combination of these three parameters lets you optimize the search for your user entries and reduce the load on your LDAP directory. For example, if your users are located in a dedicated branch of your LDAP structure, specify it in the first constructor argument to avoid searching the entire tree.
