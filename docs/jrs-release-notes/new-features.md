# New Features

This section describes new features introduced in the Jaspersoft BI Suite Version 9.0.0 release.

For the list of new features added to versions 8.x.x, refer to the following list:

- [Version 8.0.x Release Notes](https://community.jaspersoft.com/documentation/?version=v8.0.1)
- [Version 8.1.x Release Notes](https://community.jaspersoft.com/documentation/?version=v8.1)
- [Version 8.2.x Release Notes](https://community.jaspersoft.com/documentation/?version=v8.2.0)

To view the new features added to the various products of Jaspersoft BI Suite, refer to the following list:

- JasperReports® Server 9.0.0
- Jaspersoft® Studio 9.0.0
- JasperReports® Library 9.0.0
- JasperReports® Web Studio Version 3.0.0

## JasperReports® Server 9.0.0

For JasperReports® Server 9.0.0, the following improvements have been added:

- **Alerting in Report Viewer**

    In the JasperReports® Server Report Viewer toolbar for Tables and Crosstabs, a new Alerting feature introduces the ability for you to set up alerts to monitor your data. You can use this functionality to receive notifications whenever there is a change in the data. The alerting feature can be configured based on specified thresholds, data points, and conditions during the alert setup process. You receive email notifications for the triggered alert after getting the specified condition matching the threshold value. You can conveniently access and manage your alerts on the **Schedules** and **Alerts** page.

    For more information, see JasperReports® Server User Guide.
- **Drill Up and Down the Charts**

    JasperReports® Server now offers the capability to drill up and down the charts. You can drill down to move from a higher level of data to a granular level. You can click a data point in a chart that contains hierarchical data to view detailed data.

    For more information, see JasperReports® Server User Guide.
- **Hyperlink Interactivity for Jaspersoft® Studio Reports in Dashboard**

    Reports created in Jaspersoft® Studio now offer support for a new hyperlink type called **dashlet**. This feature enhances interactivity by allowing integration with other dashlets within JasperReports® Server Dashboards. You can dynamically link hyperlink values as parameters to interact with and change the view of other dashlets.

    For more information, see JasperReports® Server User Guide and *Jaspersoft® Studio User Guide*.
- **Advanced Date Time Calculations**

    New Date Time functions are introduced for adhoc calculated fields, you can now perform calculations such as "Year to Date", "Period to Period", and "Period over Period".

    To support these calculations, the date grouping function **Quarter and Month** was renamed to **Quarter and Year** and the date grouping function **Month** was renamed to **Month and Year**. The new date grouping function of **Quarter and Month** now groups only by quarter or only by month.

    You also have the flexibility to set the Fiscal Year start, providing control over the calculation start point.

    For more information, see JasperReports® Server User Guide.
- **UI/UX Enhancements**

    - Ability to view the status of schedules.

        You can now view the status of the scheduled jobs in the Status column of the Schedules page. For more information, see JasperReports® Server User Guide.
    - Ability to set the default visualization type.

        A `superuser` can select the default visualization type from the dropdown when a new AdHoc view is created. For more information, see *JasperReports® Server Administrator Guide.*
    - Ability to set **Always prompt** for input controls.

        A `superuser` can set the **Always prompt**. When this option is selected, the **Input Controls** dialog opens and the `superuser` is prompted when the AdHoc report runs. For more information, see *JasperReports® Server Administrator Guide.*

- **AdHoc Component in Reports**

    A new AdHoc component is introduced for JRXML to establish a connection between AdHoc Views and the corresponding AdHoc Reports generated from those views. Now any modifications made to the parent AdHoc View are automatically reflected in the AdHoc Reports. You also have the flexibility to revert AdHoc Reports to the old format by applying a non-default report template. For more information, see JasperReports® Server User Guide.
- **Updates to JNDI Data Sources**

    JNDI security now enables access control to data sources. The new version includes two new JNDI data sources, namely `jasperserverSystemAnalytics`, and `jasperserverAuditAnalytics`, both configured with read-only access.

    Administrators can enable access control to the `jasperserver` JNDIs by changing the `metadata.hibernate.jndi.restrictedAccess.enabled` property in hibernate properties.

    For more information, see *JasperReports® Server Administrator Guide* and *JasperReports® Server Security Guide*.

- **Trino Integration**

    JasperReports® Server now offers the capability to utilize Trino as a data source for reports and analysis. It is integrated with the open-source distributed SQL query engine designed for high-performance querying and analysis across different data sources in various formats and locations.

    For more information, see *JasperReports® Server Administrator Guide* and *JasperReports® Server Data Management Using Domains*.
- **OAuth with OpenID**

    JasperReports® Server now supports the capability to integrate with an OAuth OpenID provider, serving as both the user authentication mechanism and the source for user metadata. JasperReports® Server now has out-of-the-box support for various OAuth providers that implement the OpenID protocol, such as Okta, AWS Cognito, and more. The latest enhancements include a simplified Single Sign-on (SSO) configuration process, improving the setup by allowing changes to be made in a single properties file. This eliminates the need for updating XML files, making the configuration experience more straightforward and efficient.

    For more information, see *JasperReports® Server External Authentication Cookbook*.
- **Logging and Monitoring Improvements**

    In the latest release of JasperReports® Server, the logging format is now customizable to include additional context information such as:

    - USER_ID: The username used for login.
    - SESSION_ID: The Session ID of the logged in user.
    - RESOURCE_URI: The URI of the utilized resource (if applicable).
    - REQUEST_TYPE: The HTTP request type (for example, GET, POST, DELETE, or PUT).
    - REQUEST_STATUS: The HTTP request status code (for example, 200).
    - TIME_TAKEN: The duration of a request is in milliseconds.

    Additionally, a new diagnostic tool has been added to capture the current state of JasperReports® Server.

    For more information, see *JasperReports® Server Administrator Guide*.
- **Sending Emails Using Office 365**

    You can configure the scheduler to utilize Microsoft Graph API authentication for sending emails through Office 365.

    For more information, see *JasperReports® Server Administrator Guide* and the *JasperReports® Server Installation Guide*.

- **Admin Console Enhancements**

    JasperReports® Server introduces an addition to its Admin Console, providing administrators with the capability to access detailed information across **Schedules**, **Alerts**, and **Diagnostic** tabs. It is important to note that the **Alerts** tab in the Admin Console is in beta, which means it might not be fully stable or officially supported at this time.

    For more information, see *JasperReports® Server Administrator Guide*.
- JasperReports® Server **and** JasperReports® Web Studio **integration**

    JasperReports® Server now incorporates JasperReports® Web Studio version 3.0.0, introducing new features, and enhancements aimed at simplifying the creation of pixel-perfect reports. Additionally, JasperReports® Web Studio includes two supplementary applications that can be installed directly within JasperReports® Server or accessed remotely, further extending its capabilities, like previewing or managing Report resources in the JasperReports® Server repository.

    For more information, see *JasperReports® Server Administrator Guide*, *JasperReports® Server Installation Guide* and *JasperReports® Server Source Build Guide*.

    For the list of new features in JasperReports® Web Studio, see JasperReports® Web Studio Version 3.0.0.

- **Simplified Report Unit Creation Flow**

    When generating the report unit, you can select the **Use a blank JRXML** option from the **Report Unit** wizard. Selecting this option results in the creation of a report unit containing a blank report template (JRXML). After submitting, this JRXML is automatically opened in the integrated JasperReports® Web Studio. In this environment, you can seamlessly create or modify pixel-perfect reports with ease.
- **Tracing using OpenTelemetry**

    You can now track scheduled job execution or report execution using OpenTelemetry. This feature not only helps to identify performance bottlenecks but also simplifies the optimization of report execution by capturing and analyzing traces. It is particularly useful in cases of slower report executions or issues with report input controls.

    For more information about how to configure the OpenTelemetry server and agent, see *JasperReports® Server Administrator Guide.*
- **Multi-tenant Scheduler Configuration**

    The JasperReports® Server Scheduler introduces flexibility by allowing mail configuration to be defined at the server, tenant, or user level. For example, different sender or mail providers can be defined per tenant or user.

    For more information, see *JasperReports® Server Administrator Guide*.
- **Ability to Define User Roles That Cannot be Deleted.**

    Administrators can now define users that cannot be deleted. This could be useful, for example, to prevent the accidental deletion of `superuser` or `jasperadmin` roles.

    For more information, see the *Preventing Deletion of a User* section in *JasperReports® Server Administrator Guide*.
- **New property `outputControlMapForContexts` Added for Hiding Stack Trace Messages**

    The `outputControlMapForContexts` property has been introduced to override the existing properties of `outputControlMap` property of `exceptionOutputManager` in `/jasperserver-pro/rest_v2/contexts` flow. On using this property to query ROLE_ADMINISTRATOR users, an error message is displayed in the domain designer.

    The runtime SQL exception of `exceptionOutputManager` bean, in contexts flow, is enabled allowing you to control the response.

    For more information, see *JasperReports® Server Security Guide*.
- **New properties** `calenderTrigger.resetStartTimeOnImport` **and** `simpleTrigger.resetStartTimeOnImport` **Added for Imported Scheduled Jobs**

    When importing scheduled jobs, all calendar jobs with misfired triggers are re-executed. This results in unwanted and unplanned executions. This can be overcome by changing the Misfire policy on the server. But, that impacts all other jobs along with the calendar trigger. To avoid changing the misfire policy globally for all jobs with trigger, the following properties are added:

    - `calenderTrigger.resetStartTimeOnImport`
    - `simpleTrigger.resetStartTimeOnImport`

    For more information, see Configuring Report Scheduling in *JasperReports® Server Administrator Guide* and *JasperReports® Server Installation Guide*.

## Jaspersoft® Studio 9.0.0

For Jaspersoft® Studio 9.0.0, the following improvements have been added:

- **Hyperlink Interactivity for Jaspersoft® Studio Reports in Dashboard**

Reports created in Jaspersoft® Studio now offer support for a new hyperlink type called **dashlet**. This feature enhances interactivity by allowing integration with other dashlets within JasperReports Server Dashboards. You can dynamically link hyperlink values as parameters to interact with and change the view of other dashlets.

- **Added new AdHoc component for Jaspersoft® Studio**

A new AdHoc component is introduced for JRXML to establish a connection between AdHoc Views and the corresponding AdHoc Reports generated from those views. Now any modifications made to the parent AdHoc View is automatically reflected in the AdHoc Reports. You also have the flexibility to revert AdHoc Reports to the old format by applying a non-default report template. For more information, see JasperReports® Server User Guide.

- **Google Map Component Improvements**

    - Added support for API KEY for preview/pickup dialogs.
    - Added a custom option to the Jaspersoft® Studio (Professional).ini file to disable the Google Map interactive usage. The flag `Dcom.jaspersoft.studio.widgets.googlemap.disabled` can be set to `true` to disable the Google Map interactive usage.
- RCP version is now based on the Eclipse 4.29 platform.
- Updated the bundled JRE to Adoptium Temurin OpenJDK 17.0.8.1+1 (ex Adopt OpenJDK).
- Added FastExcel-Reader library (version 0.15.6) to support the new Excel datasource implementation.
- Full support for JasperReports® Library 6.21.0.

## JasperReports® Library 9.0.0

For JasperReports® Library 9.0.0, the following improvements have been added:

- Support for PDF/A-2a, PDF/A-2b, PDF/A-2u, PDF/A-3a, PDF/A-3b, PDF/A-3u.
- JRPptxExporter to support report PPT document using tables as its content.
- Support for WEBP images.

## JasperReports® Web Studio Version 3.0.0

For JasperReports® Web Studio 3.0.0, the following improvements have been added:

- **Drag and Drop Field**

Report creation gets simpler with the drag and drop field feature. You can now drag fields from the dataset view and drop them into the report design. A TextField is created automatically with the corresponding expression.

- **Expression Editor**

You can use the expression editor to edit an expression. It includes two panels, one showing all the dataset objects that can be used in the expression and the second showing the expression itself.

- **Validation and Refactoring of the Dataset Model**

You can use the automatic validation of the model to view errors in the report. If you change any dataset object, all the references are automatically updated in the report template.

- **Built-in Parameters Prompts**

You can set up report parameters using the Parameters prompt. The support for built-in parameters, such as, Local time zone, ignore pagination, max rows, and so on, is added.

- **Image and Subreport Selection**

You can now browse and select elements from the repository when selecting the target resource for an image, subreport or style template. The path is:

- **Files and Folders**

    - Select file resources: A dialog to help you find files is introduced. This is helpful for properties that point to a file in the repository.
    - Upload Folders: You can upload files or folders into any repository.
    - Download files and folders: You can compress the files or folders and download them as zipped files.
- **Copy and Paste in the Designer**

With the improved report layout designer, you can now copy and paste elements in it. You can use the standard shortcut keys or the context menu option.

- **Jackrabbit Repository**

JasperReports® Web Studio 3.0.0 offers the capability to utilize Jackrabbit as a repository, providing multiple options to store resources, such as, files, relational database, MongoDB. Jackrabbit repository provides the flexibility to use different authentication providers, like Google, GitHub, Cognito, and Invision.

- **Simplified Report Unit Creation Flow**

When generating the report unit, you can choose **Use a blank JRXML**. Selecting this option results in the creation of a report unit containing a blank report template (JRXML). After submitting, this JRXML is automatically opened in the integrated JasperReports® Web Studio. In this environment, you can seamlessly create or modify pixel-perfect reports with ease.

- **Whitlabelling**

By providing a custom Cascading Style Sheets (CSS), it is possible to customize the look and feel of any page in JasperReports® Web Studio. This includes colors, background pictures, and elements on each page. The branding options include the ability to specify custom content for the about dialog. The logo can be changed by using the custom CSS.

- **Docker Support**

You can now run the standalone JasperReports® Web Studio 3.0.0 from docker.
