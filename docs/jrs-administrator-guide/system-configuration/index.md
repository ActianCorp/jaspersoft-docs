# System Configuration

You can change the default behavior of JasperReports Server by editing the system's configuration. The configuration is defined by a set of properties and their values.

The properties are stored in configuration files located in various folders under the &lt;js-install&gt; directory, which is the root of your JasperReports Server installation. To change the configuration, you edit these files and then restart the server.

A few of the most commonly edited properties are available to the system admin through the user interface (UI). Changes to these properties take effect immediately, are stored in the repository, and override the equivalent values stored in files, even after the server restarts

This chapter describes a subset of the properties in the configuration files. Settings that affect security are covered in *JasperReports Server Security Guide*. Configuration of the auditing and monitoring features is covered in [Configuring Auditing and Monitoring](../server-diagnostics/configuring-auditing-and-monitoring.md). More options are described in the *JasperReports Server Installation Guide*.

Because the locations of files described in this chapter vary with your application server, the paths specified here are relative to the deployed WAR file for the application. For example, the applicationContext.xml file is shown as residing in the WEB-INF folder; if you use the Tomcat application server bundled with the installer, the default path to this location is:

C:\\Program Files\\jasperreports-server-8.2.0\\apache-tomcat\\webapps\\jasperserver -pro \\WEB-INF

!!! warning
    !!! note
        Use caution when editing the properties described in this chapter. Inadvertent changes may cause unexpected errors throughout JasperReports Server that may be difficult to troubleshoot. Before changing any files, back them up to a location outside of your JasperReports Server installation.

    !!! note
        Do not modify settings that are not described in the documentation. Even though some settings may appear straightforward, values other than the default may not work properly and can cause errors.

This chapter contains the following sections:

- [Configuration Settings in the User Interface](configuration-settings-in-the-user-inter.md)
- [Configuration for Using Proxies](configuration-for-using-proxies.md)
- [Configuration for Session Persistence](configuration-for-session-persistence.md)
- [Enabling Compression in Tomcat](enabling-compression-in-tomcat.md)
- [Configuring Ad Hoc](configuring-ad-hoc.md)
- [Enabling Data Snapshots](enabling-data-snapshots.md)
- [Enabling Data Staging](enabling-data-staging.md)
- [Configuring Cloud Services](configuring-cloud-services.md)
- [Configuring Domains](configuring-domains.md)
- [Configuring JasperReports Library](configuring-jasperreports-library.md)
- [Disabling Open In Editor Option](disabling-open-in-editor-option.md)
- [Configuring Input Control Behavior](configuring-input-control-behavior.md)
- [Configuring the Scheduler](configuring-the-scheduler.md)
- [Configuring Report Thumbnails](configuring-report-thumbnails.md)
- [Configuring the Heartbeat](configuring-the-heartbeat.md)
- [Configuring the Online Help](configuring-the-online-help.md)
- [Configuring JasperReports Web Studio Access](configuring-jasperreports-web-studio-acc.md)
