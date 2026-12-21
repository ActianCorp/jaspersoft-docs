---
title: "Working With Jaspersoft Studio Professional"
---

# Working With Jaspersoft Studio Professional

Jaspersoft Studio enables you to create sophisticated, pixel-perfect reports on the desktop and upload those reports to JasperReports Server on AWS. Jaspersoft Studio allows you to create sophisticated layouts containing charts, images, subreports, crosstabs, and more.

## Downloading Jaspersoft Studio

Jaspersoft Studio is available as an Eclipse Rich Client Package (RCP), downloadable from the following location: [http://community.jaspersoft.com/project/jaspersoft-studio/releases](http://community.jaspersoft.com/project/jaspersoft-studio/releases).

See the Jaspersoft Studio User Guide for instructions on how to install Jaspersoft Studio on your local machine and installing your license.

## Connecting Jaspersoft Studio to Your Data

1. To create a new Data Adapter (called Data Source in Jaspersoft Studio), in Jaspersoft Studio, click the Create Data Adapter icon to display the Data Adapter Wizard.

<figure markdown="span">
  ![](../assets/content/resources/images/CreateDataAdapterbutton.png)
  <figcaption markdown="span">*Figure 19:* Create Data Adapter button</figcaption>
</figure>

2. Select the data source type. For Amazon RDS and Redshift, use **JDBC**. Then click **Next**.

<figure markdown="span">
  ![](../assets/content/resources/images/Data_Adapter_Wizard_403x356.png)
  <figcaption markdown="span">*Figure 20:* Selecting a data source type</figcaption>
</figure>

3. Add the **JDBC Driver**. You may need to search the web for one that corresponds to your RDBMS or other technology on your EC2 instance.

<figure markdown="span">
  ![](../assets/content/resources/images/Entering_your_database_location_444x310.png)
  <figcaption markdown="span">*Figure 21:* Entering your database location</figcaption>
</figure>

4. Enter the **JDBC Url**. This is the Endpoint URL from your Amazon EC2 dashboard (including the port) and database type.

<figure markdown="span">
  ![](../assets/content/resources/images/03000016_550x422.png)
  <figcaption markdown="span">*Figure 22:* Locating the Endpoint</figcaption>
</figure>

5. Click the **Driver Classpath** tab and select the local path of the driver.

<figure markdown="span">
  ![](../assets/content/resources/images/03000018.png)
  <figcaption markdown="span">*Figure 23:* Selecting the driver classpath</figcaption>
</figure>

6. Test the connection.

## Connecting Jaspersoft Studio Pro to the JasperReports Server Repository

You need to connect to the Jaspersoft Studio repository to manage and schedule reports

**To define the Repository Explorer's connection**

1. In Jaspersoft Studio, select **Window** > **Show Views** > **Other….**

<figure markdown="span">
  ![](../assets/content/resources/images/0300001A.png)
  <figcaption markdown="span">*Figure 24:* **Window** > **Show Views** > **Other….** menu</figcaption>
</figure>

2. Select **Repository Explorer**.

<figure markdown="span">
  ![](../assets/content/resources/images/0300001B.png)
  <figcaption markdown="span">*Figure 25:* Selecting the Repository Explorer</figcaption>
</figure>

3. Select the instance’s URL. It should start with `ec2`.

<figure markdown="span">
  ![](../assets/content/resources/images/0300001C_550x328.png)
  <figcaption markdown="span">*Figure 26:* Selecting the instance URL</figcaption>
</figure>

4. Right-click the name of your instance to create a JasperReports Server repository connection.

<figure markdown="span">
  ![](../assets/content/resources/images/0300001D.png)
  <figcaption markdown="span">*Figure 27:* Creating the JasperReports Server repository connection</figcaption>
</figure>

5. Fill in the instance’s url, but don’t add the port ID number. Make sure to include `/jasperserver-pro/` at the end of the path.

<figure markdown="span">
  ![](../assets/content/resources/images/0300001E_550x456.png)
  <figcaption markdown="span">*Figure 28:* Filling in the instance URL</figcaption>
</figure>

From here you should follow the Jaspersoft Studio documentation on how to create reports. There is also online training and tutorials available here:

[http://community.jaspersoft.com/wiki/jaspersoft-studio-tutorials-archive](http://community.jaspersoft.com/wiki/jaspersoft-studio-tutorials-archive)
