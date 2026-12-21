# Securing Data in a Domain

You may need to restrict access to the data in a Domain accessed by multiple users. For example, you may allow managers to analyze data across their department but allow individual contributors to see only their own data. For this purpose, Domains support security files.

!!! note
    !!! note
        This section describes functionality that can be restricted by the software license for JasperReports Server. If you don’t see some of the options described in this section, your license may prohibit you from using them. To find out what you are licensed to use, or to upgrade your license, contact Jaspersoft.

    !!! note
        This chapter describes tasks only administrators can perform.

When Domain security is properly configured, a user sees only the data they're meant to see. You define Domain security by writing data access filtering rules in XML and uploading them as a new security file in the Domain Designer. These rules are powerful and flexible, and can be based on multiple aspects like user roles or attributes.

The power of this solution is best presented as an example business case. This section describes a fictional company’s implementation of Domains in JasperReports Server—from both a business perspective and an implementation perspective.

!!! note
    !!! note
        As of reslease 6.0, JasperReports Server supports hierarchical attributes (user, organization, and server levels). The examples in this chapter still work, but they do not demonstrate the cascading functionality of hierarchical attributes. See [Using Server Attributes in Design Files](../xml-design-file-reference/using-server-attributes-in-design-files.md) for information on implementing hierarchical attributes.

For details about the basics of Domains, see [Understanding Domains](../understanding-domains/index.md), [Working with the Domain Designer](../working-with-the-domain-designer/index.md), [Working with Domain Files](../working-with-domain-files/index.md), and [XML Design File Reference](../xml-design-file-reference/index.md). For information about how recent changes to application configuration may effect Domain security, see the JasperReports Server Security Guide.

This chapter includes the following sections:

- [Business Case](business-case.md)
- [Process Overview](process-overview.md)
- [Sales Domain](sales-domain.md)
- [Roles, Users, and Attributes](roles-users-and-attributes.md)
- [Setting Up Logging and Testing](setting-up-logging-and-testing.md)
- [Creating a Domain Security File](creating-a-domain-security-file.md)
- [Testing and Results](testing-and-results.md)
- [Domain and Security Recommendations](domain-and-security-recommendations.md)
