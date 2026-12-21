---
title: "Specifying userDnPatterns Parameters"
---

# Specifying userDnPatterns Parameters

If you have a fixed structure of user entries and the login name of the user appears in the RDN of your user entries, you can configure the `JSBindAuthenticator` bean with patterns to match them. The patterns are not included in the sample file, but can easily be added:

1. In sample-applicationContext-externalAuth-LDAP\[-mt\].xml, locate the `ldapAuthenticationProvider` bean. The unnamed bean of class `JSBindAuthenticator` is the first constructor argument.
2. Add the `userDnPatterns` property in `JSBindAuthenticator`.
3. Configure one or more patterns for matching the RDNs of user entries. For each value in the list, the server substitutes the login name entered by the user for the `{0}` placeholder, then creates a DN by appending the base DN from the LDAP URL. The LDAP URL is specified in [Setting the LDAP Connection Parameters](ldap-setting-connection-parameters.md#ldap_2113648490_1040402). JasperReports Server attempts to bind to the LDAP directory with the DN created with each pattern in the order they are given.

|   |   |
| --- | --- |
| ![](../../assets/content/resources/images/note-icon-ns.png) | When you enter a pattern for RDN matching, make sure to use only the relative DN. Do not include the base DN that you set up when creating the LDAP connection parameters. |

In the example below, JasperReports Server looks for a user whose given login name appears in the `uid` attribute of the RDN in the `ou=users` branch of the LDAP directory:

|   |
| --- |
| <code>&lt;bean id="ldapAuthenticationProvider" class="com.jaspersoft.jasperserver.api.security.<br>&nbsp;&nbsp;&nbsp;&nbsp;externalAuth.wrappers.spring.ldap.JSLdapAuthenticationProvider"&gt;<br>&nbsp;&nbsp;&lt;constructor-arg&gt;<br>&nbsp;&nbsp;&nbsp;&nbsp;&lt;bean class="com.jaspersoft.jasperserver.api.security.externalAuth.wrappers.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;spring.ldap.JSBindAuthenticator"&gt;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;constructor-arg&gt;&lt;ref bean="ldapContextSource"/&gt;&lt;/constructor-arg&gt;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;property name="userDnPatterns"&gt;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;list&gt;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;value&gt;uid=&#123;0&#125;,ou=users&lt;/value&gt;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;/list&gt;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&lt;/property&gt;<br>&nbsp;&nbsp;&nbsp;&nbsp;&lt;/bean&gt;<br>&nbsp;&nbsp;&lt;/constructor-arg&gt;<br>&nbsp;&nbsp;...<br>&lt;/bean&gt;</code> |

Notice that the domain name value only specifies ou=users. This is combined with the base DN defined by the `external.ldapUrl` property in the default_master.properties file or the `constructor-arg` value in the `ldapContextSource` bean to create the full DN.
