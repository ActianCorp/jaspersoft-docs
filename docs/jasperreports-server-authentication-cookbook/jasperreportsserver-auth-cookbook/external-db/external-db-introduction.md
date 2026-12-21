---
title: "External Database Authentication"
---

# <a id="external-db_4195283739_1010107"></a>External Database Authentication

This chapter shows how to configure JasperReports Server to perform external authentication and authorization using tables in an external database. To help you with this, the JasperReports Server deployment includes a sample file, sample-applicationContext-externalAuth-db-mt.xml, that serves as a template for external database authentication. Customizing this template should satisfy the requirements of most external database authentication cases.

This chapter assumes you have some familiarity with Spring Security filter chains. Examples in this chapter assume you are running JasperReports Server on an application server, such as Apache Tomcat, and an external SQL database.

This chapter contains the following sections:

- [Overview of External Database Authentication](external-db-authentication-steps.md#external-db_4195283739_1020924)
- [Configuring JasperReports Server for External Database Authentication](external-db-configuring-jrs.md#external-db_4195283739_1014091)
- [Beans to Configure](external-db-beans.md#external-db_4195283739_1014515)
- [Configuring User Authentication and Authorization via Database Queries](external-db-authentication-queries.md#external-db_4195283739_1027462)
- [Setting the Password Encryption](external-db-password-encryption.md#external-db_4195283739_1033191)
- [Mapping User Roles](external-db-mapping-roles.md#external-db_4195283739_1031434)
- [Setting the User Organization](external-db-setting-user-organization.md#external-db_4195283739_1031259)
- [Setting the Database Connection Parameters](external-db-setting-connection-parameters.md#external-db_4195283739_1017060)
- [Configuring the Login Page for a Single-Organization Deployment](external-db-single-org-login.md#external-db_4195283739_1030870)
- [Restarting JasperReports Server](external-db-jrs-restart.md#external-db_4195283739_1030876)
