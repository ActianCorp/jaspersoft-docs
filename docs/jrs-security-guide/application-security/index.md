# Application Security

This chapter describes the configuration settings that protect JasperReports Server and its users from unauthorized access. The configuration properties appear in two locations:

- Some properties must be configured during the installation and deployment phase, before users access the server. These settings are configured through files used by the installation scripts. These settings are available only when performing a WAR file installation.
- Properties you can configure after installation are located in files in various folders. Configuration file paths are relative to the &lt;js-install&gt; directory, which is the root of your JasperReports Server installation. To change the configuration, edit these files then restart the server.

Because the locations of files described in this chapter vary with your application server, the paths specified in this chapter are relative to the deployed WAR file for the application. For example, the applicationContext.xml file is shown as residing in the WEB-INF folder. If you use the Tomcat application server bundled with the installer, the default path to this location is:

C:\\Program Files\\jasperreports-server-9.0.0\\apache-tomcat\\webapps\\jasperserver-pro\\WEB-INF

!!! warning
    !!! note
        Use caution when editing the properties described in this chapter. Inadvertent changes may cause unexpected errors throughout JasperReports® Server that may be difficult to troubleshoot. Before changing any files, back them up to a location outside of your JasperReports® Server installation.

    !!! note
        Do not modify settings not described in the documentation. Even though some settings may appear straightforward, values other than the default may not work properly and may cause errors.

This chapter contains the following sections:

- [Encrypting Passwords in Configuration Files](encrypting-passwords-in-configuration-fi.md)
- [Configuring CSRF Protection](configuring-csrf-protection.md)
- [Configuring XSS Protection](configuring-xss-protection.md)
- [Protecting Against SQL Injection](protecting-against-sql-injection.md)
- [Protecting Against XML External Entity Attacks](protecting-against-xml-external-entity-a.md)
- [Protecting Against Clickjacking Attacks](protecting-against-xml-external-entity-a.md)
- [Restricting File Uploads](restricting-file-uploads.md)
- [Restricting Groovy Access](restricting-groovy-access.md)
- [Hiding Stack Trace Messages](hiding-stack-trace-messages.md)
- [Defining a Cross-Domain Policy for Flash](defining-a-cross-domain-policy-for-flash.md)
- [Enabling SSL in Tomcat](enabling-ssl-in-tomcat.md)
- [Disabling Unused HTTP Verbs](disabling-unused-http-verbs.md)
- [Configuring HTTP Header Options](configuring-http-header-options.md)
- [Setting the Secure Flag on Cookies](setting-the-secure-flag-on-cookies.md)
- [Setting httpOnly for Cookies](setting-httponly-for-cookies.md)
- [Protection Domain Infrastructure in Tomcat](protection-domain-infrastructure-in-tomc.md)
- [Encrypting Passwords in URLs](encrypting-passwords-in-urls.md)
- [Host Header Injection Protection](host-header-injection-protection.md)
