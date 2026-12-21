# Working With Jaspersoft Studio Professional

Jaspersoft Studio enables you to create sophisticated, pixel-perfect reports on the desktop and upload those reports to JasperReports Server on AWS. Jaspersoft Studio allows you to create sophisticated layouts containing charts, images, subreports, crosstabs, and more.

## Downloading Jaspersoft Studio

Jaspersoft Studio is available as an Eclipse Rich Client Package (RCP), downloadable from the following location: [http://community.jaspersoft.com/project/jaspersoft-studio/releases](http://community.jaspersoft.com/project/jaspersoft-studio/releases).

See the Jaspersoft Studio User Guide for instructions on how to install Jaspersoft Studio on your local machine and installing your license.

## Connecting Jaspersoft Studio to Your Data

1. To create a new Data Adapter (called Data Source in Jaspersoft Studio), in Jaspersoft Studio, click the Create Data Adapter icon to display the Data Adapter Wizard.

    ![](images/createdataadapterbutton-89ae2f.png)

    *Figure 19: Create Data Adapter button*
2. Select the data source type. For Amazon RDS and Redshift, use **JDBC**. Then click **Next**.

    ![](images/data-adapter-wizard-403x356-858d27.png)

    *Figure 20: Selecting a data source type*
3. Add the **JDBC Driver**. You may need to search the web for one that corresponds to your RDBMS or other technology on your EC2 instance.

    ![](images/entering-your-database-location-444x310-6e48a6.png)

    *Figure 21: Entering your database location*
4. Enter the **JDBC Url**. This is the Endpoint URL from your Amazon EC2 dashboard (including the port) and database type.

    ![](images/03000016-550x422-4dc962.png)

    *Figure 22: Locating the Endpoint*
5. Click the **Driver Classpath** tab and select the local path of the driver.

    ![](images/03000018-40ea0e.png)

    *Figure 23: Selecting the driver classpath*
6. Test the connection.

## Connecting Jaspersoft Studio Pro to the JasperReports Server Repository

You need to connect to the Jaspersoft Studio repository to manage and schedule reports

**To define the Repository Explorer's connection**

1. In Jaspersoft Studio, select **Window** &gt; **Show Views** &gt; **Other….**

    ![](images/0300001a-d1b740.png)

    *Figure 24: Window &gt; Show Views &gt; Other…. menu*
2. Select **Repository Explorer**.

    ![](images/0300001b-9fd7e9.png)

    *Figure 25: Selecting the Repository Explorer*
3. Select the instance’s URL. It should start with `ec2`.

    ![](images/0300001c-550x328-385697.png)

    *Figure 26: Selecting the instance URL*
4. Right-click the name of your instance to create a JasperReports Server repository connection.

    ![](images/0300001d-dd1f17.png)

    *Figure 27: Creating the JasperReports Server repository connection*
5. Fill in the instance’s url, but don’t add the port ID number. Make sure to include `/jasperserver-pro/` at the end of the path.

    ![](images/0300001e-550x456-7cfd14.png)

    *Figure 28: Filling in the instance URL*

From here you should follow the Jaspersoft Studio documentation on how to create reports. There is also online training and tutorials available here:

[http://community.jaspersoft.com/wiki/jaspersoft-studio-tutorials-archive](http://community.jaspersoft.com/wiki/jaspersoft-studio-tutorials-archive)
