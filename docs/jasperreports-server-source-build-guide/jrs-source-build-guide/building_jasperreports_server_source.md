---
title: "Building JasperReports Server Source Code"
---

# <a id="chapters_4129060494_1084504"></a>Building JasperReports Server Source Code

!!! note "Note"

    This document describes how to build from a command-line shell in Linux or Windows. It does not address the process of building within an IDE (Integrated Development Environment) such as Eclipse or IntelliJ.

## Introduction to Buildomatic Source Build Scripts

The JasperReports Server source code comes with a set of configuration and build scripts based on Apache Ant known as the buildomatic scripts. You will find these scripts in the following directory:

&lt;js-src>/jasperserver/buildomatic

The buildomatic scripts automate most aspects of configuring, building, and deploying the source code. Apache Ant is bundled into the source code distribution to simplify the setup.

## Downloading and Unpacking JasperReports Server Source Code

### Downloading the Source Archive

Download the source code package zip for the commercial version of JasperReports Server from [Jaspersoft Technical Support](https://www.jaspersoft.com/support) . The download package is `js-jrs_10.0.0_src.zip`.

For access to the site, contact technical support or your sales representative.

### Unpacking the Source Archive

Unpack the `js-jrs_10.0.0_src.zip` file to a directory location, such as `C:\` or `/home/<user>`. The resulting location is referred to as `<js-src>` in this document.

|   |   |
| --- | --- |
| Windows: | &lt;js-src> example is C:\\JasperReports-Server-10.0.0-src |
| Linux: | &lt;js-src> example is /home/&lt;user>/JasperReports-Server-10.0.0-src |

!!! note "Note"

    The source build may use paths that exceed the 260-character limit on Windows. To extract the package, **Enable NTFS long paths** (Windows 10 only) or use a third-party file archiver such as 7-Zip.

### Source Code Package Structure

After you have unpacked the zip file, the folder directory has the following structure:

| Directory or file | Description |
| --- | --- |
| `<js-src>/apache-ant` | Bundled version of Apache Ant build tool |
| `<js-src>/jasperserver` | JasperReports Server open source code for core functionality |
| `<js-src>/jasperserver-pro` | JasperReports Server source code for commercial functionality |
| `<js-src>/jasperserver-repo` | Dependent jar files (not readily available publicly) |
| `<js-src>/jasperserver-ui` | JasperReports Server source code for UI |

!!! note "Note"

    The repo-path variable can be set to point to the location of the `js-jrs_js-jrs_10.0.0_repo.zip` / `./repository` directory.

## Check Apache Ant

The Apache Ant tool is bundled (pre-integrated) into the source code distribution package. So you do not need to download or install Ant to run the buildomatic scripts. For example:

`cd <js-src>/jasperserver/buildomatic`

`js-ant help` or

`../js-ant help` (Linux)

If you do not use the bundled version of Apache Ant, we recommend using the 1.10.*latest* version.

## <a id="chapters_4129060494_1043419"></a>Configuring the Buildomatic Properties

The buildomatic scripts are found at the following location:

`<js-src>/jasperserver/buildomatic`

Use the buildomatic scripts to build the source code and configure settings for a supported application server and database. The file for configuring these settings is default_master.properties. The source distribution includes a properties file for each type of database. Add your specific settings to this file and rename it to:

default_master.properties

!!! note "Note"

    When specifying paths with Apache Ant and Java in Windows, a single forward slash (/) normally works the same as “escaped” double backlashes (\\\\).

### PostgreSQL

1. Go to the buildomatic directory in the source distribution:

    ```
    cd <js-src>/jasperserver/buildomatic
    ```
2. Copy the PostgreSQL specific file to the current directory and change its name to  
    default_master.properties as shown below:

    |   |   |
    | --- | --- |
    | Windows: | `copy sample_conf\postgresql_master.properties default_master.properties` |
    | Linux: | `cp sample_conf/postgresql_master.properties default_master.properties` |
3. Edit the new default_master.properties file and set the following properties for your local environment:

    | Property | Examples |
    | --- | --- |
    | `appServerType` | appServerType=tomcat \[jboss-eap-8, wildfly, skipAppServerCheck\] |
    | `appServerDir` | appServerDir = C:\\\\Program Files\\\\Apache Software Foundation\\\\Tomcat 10.0 appServerDir = /home/&lt;user>/apache-tomcat-10.0 |
    | `dbHost` | dbHost=localhost |
    | `dbUsername` | dbUsername=postgres |
    | `dbPassword` | dbPassword=postgres |
    | `maven` | maven = C:\\\\apache-maven-3.9\\\\bin\\\\mvn.cmd<br>maven = /home/&lt;user>/apache-maven-3.9/bin/mvn |
    | `js-path` | js-path = C:\\\\JasperReports-Server-10.0.0-src\\\\jasperserver<br>js-path = /home/&lt;user>/JasperReports-Server-10.0.0-src/jasperserver |
    | `js-pro-path` | js-pro-path = C:\\\\JasperReports-Server-10.0.0-src\\\\jasperserver-pro<br>js-pro-path = /home/&lt;user>/JasperReports-Server-10.0.0-src/jasperserver-projs-pro-path = |
    | `maven.build.type` | `maven.build.type=repo` |
    | `repo-path` | repo-path = C:\\\\JasperReports-Server-10.0.0\\\\jasperserver-repo<br>repo-path = /home/&lt;user>/JasperReports-Server-10.0.0-src/jasperserver-repo |
    | `chrome.path` | chrome.path = C:/Program Files (x86)/Google/Chrome/Application/chrome.exe<br>chrome.path = /usr/bin/google-chrome |

### MySQL

1. Go to the buildomatic directory in the source distribution:

    ```
    cd <js-src>/jasperserver/buildomatic
    ```
2. Copy the MySQL specific file to the current directory and change its name to `default_master.properties`:

    |   |   |
    | --- | --- |
    | Windows: | `copy sample_conf\mysql_master.properties default_master.properties` |
    | Linux: | `cp sample_conf/mysql_master.properties default_master.properties` |
3. Edit the new `default_master.properties` file and set the following properties to your local environment:

    | Property | Examples |
    | --- | --- |
    | `appServerType` | appServerType=tomcat \[jboss-eap-8, wildfly, skipAppServerCheck\] |
    | `appServerDir` | appServerDir = C:\\\\Program Files\\\\Apache Software Foundation\\\\Tomcat 10.0 appServerDir = /home/&lt;user>/apache-tomcat-10.0 |
    | `dbHost` | `dbHost = localhost` |
    | `dbUsername` | `dbUsername = root` |
    | `dbPassword` | `dbPassword = password` |
    | `maven` | maven = C:\\\\apache-maven-3.9\\\\bin\\\\mvn.cmd<br>maven = /home/&lt;user>/apache-3.9/bin/mvn |
    | `js-path` | js-path = C:\\\\JasperReports-Server-10.0.0-src\\\\jasperserver<br>js-path = /home/&lt;user>/JasperReports-Server-10.0.0-src/jasperserver |
    | `js-pro-path` | js-pro-path = C:\\\\JasperReports-Server-10.0.0-src\\\\jasperserver-pro<br>js-pro-path = /home/&lt;user>/JasperReports-Server-10.0.0-src/jasperserver-pro |
    | `maven.build.type` | `maven.build.type=repo` |
    | `repo-path` | repo-path = C:\\\\JasperReports-Server-10.0.0-src\\\\jasperserver-repo<br>repo-path = /home/&lt;user>/JasperReports-Server-10.0.0-src/jasperserver-repo |
    | `chrome.path` | chrome.path = C:/Program Files (x86)/Google/Chrome/Application/chrome.exe<br>chrome.path = /usr/bin/google-chrome |

### Additional Databases

For `default_master.properties` configurations for other databases, please see [Source Build Setup for Other Databases](setup_for_other_databases.md#chapters_4129060494_1087080).

## Build Source Code

Now that you have set up your `default_master.properties` file, you can build the source code.

**To build JasperReports Server**

1. Set up the `default_master.properties` file for your environment (as described above).
2. Start the database server.
3. Stop the application server.
4. Run the commands shown below:

After running each Ant target in [Commands for Building JasperReports Server](#chapters_4129060494_1076982), look for the message BUILD SUCCESSFUL.

**<a id="chapters_4129060494_1076982"></a>Commands for Building JasperReports Server**

| Commands | Description |
| --- | --- |
| `cd <js-src>/jasperserver/buildomatic` |   |
| `js-ant clean-config` | (Optional) Clears the `buildomatic/build_conf/default` directory. |
| `js-ant gen-config` | (Optional) Rebuilds the `buildomatic/build_conf/default` directory. |
| `js-ant add-jdbc-driver` | Used for loading the databases |
| `js-ant build-pro` | Builds the commercial source code |
| `js-ant create-load-js-db-pro` | (Optional) Creates and loads the `jasperserver` database, imports core bootstrap data |
| `js-ant deploy-webapp-pro` | (Optional) Deploys the `jasperserver``-pro` war file to the application server |
| `js-ant deploy-jrws` | (Optional) Deploys only JasperReports Web Studio apps in the configured app path in `default_master.properties`. |

!!! note "Note"

    Installing JasperReports Server automatically generates encryption keys that reside on the file system. These keys are stored in a dedicated Jaspersoft keystore. Make sure that this keystore is properly secured and backed up, as described in the *JasperReports Server Security Guide*.

## Set Java Options

JasperReports Server needs Java memory options that are larger than the standard defaults. For information about additional Java options, see [Setting Java JVM Options](java_options_and_jrs_license.md#appendices_1969086674_1153623).

### Set Increased JAVA_OPTS Settings

JasperReports Server needs greater heap settings for all functionality to operate. For testing your deployed JasperServer, set your JAVA_OPTS to the same default values described in the *JasperReports Server Installation Guide*. The following shows the minimum recommended settings; you may need to increase these according to your usage.

<table markdown="1">
<tr>
<td colspan="2" markdown="span">JVM Options on Linux and Mac OSX (64 bit)</td>
</tr>
<tr>
<td markdown="span">Options for all app servers</td>
<td markdown="span">export JAVA_OPTS="$JAVA_OPTS -Xms2048m -Xmx4096m -Xss2m"</td>
</tr>
</table>

<table markdown="1">
<tr>
<td colspan="2" markdown="span">JVM Options on Windows (64 bit)</td>
</tr>
<tr>
<td markdown="span">Options for all app servers</td>
<td markdown="span">set JAVA_OPTS=%JAVA_OPTS% -Xms2048m -Xmx4096m -Xss2m</td>
</tr>
</table>

Add these settings to your application server startup script:

|   |   |   |
| --- | --- | --- |
| Apache Tomcat: | `<tomcat>/bin/setclasspath.sh` | (`.bat` for Windows) |
| JBoss: | `<jboss>/bin/standalone.conf` | (`.bat` for Windows) |

For details on setting Java memory options, please see [Setting Java JVM Options](java_options_and_jrs_license.md#appendices_1969086674_1153623).

## <a id="chapters_4129060494_1085786"></a>Put jaspersoft.jrs.license in Place

JasperReports Server Commercial edition requires a license to run. An evaluation license is provided in the source code zip download package. You can use this evaluation license to get started and then replace it with one you request [Jaspersoft Technical Support](https://www.jaspersoft.com/support) or from your sales representative.

JasperReports Server looks for the license file in the home directory of the user running the application server, so copy the license to that location. You will find the license in the root of the source package:

`<js-src>/jaspersoft.jrs.license`

For more information on license configuration, please see [Configuring the JasperReports Server License File](java_options_and_jrs_license.md#appendices_1969086674_1177208).

Copy `jaspersoft.jrs.license` to the appropriate folder listed in the table below.

**License Locations**

| Operating System |   |
| --- | --- |
| Linux | `/opt/home/jasperserver` (name of the user who starts the Tomcat and mostly its jasperserver user)<br>or `$USER_HOME` |
| Mac OSX | /Users/user/ |
| Windows 7 using the bundled Tomcat | C:\\Users\\user |
| Windows 7 using an existing Tomcat Windows service | C:\\ |

## Starting JasperReports Server

You can now start your application server. Your database should already be running.

## Logging into JasperReports Server

You can now log into JasperReports Server through a web browser:

Enter the login URL with the default port number:

`http://localhost:8080/jasperserver-pro`

Log into JasperReports Server as superuser or jasperadmin:

User ID: `superuser`Password: `superuser`

User ID: `jasperadmin` Password: `jasperadmin`

If you are unable to log in or have other problems, see [Troubleshooting](troubleshooting.md#appendices_1969086674_1176162), or the *JasperReports Server Installation Guide*.

## JasperReports Server Log Files

If you encounter any startup or runtime errors, you can check the application server log files. For Apache Tomcat, you will find the log file here:

`<tomcat>/logs/catalina.out`

Also check the `jasperserver.log` file. You can increase the debug output level by editing the `log4j.properties` file.

The JasperReports Server runtime log is here:

`<tomcat>/webapps//WEB-INF/logs/jasperserver.log`

The `log4j.properties` file is here:

`<tomcat>/webapps//WEB-INF/log4j.properties`
