---
title: "Adding a Report Unit to the Server"
---

# Adding a Report Unit to the Server

This section presents an example of uploading a JRXML with resources to the server. This report has two images that need to be added.

## Selecting the Main JRXML File

If you want to validate the JRXML before uploading it, use Jaspersoft Studio. The server does not validate the JRXML when you upload it.

This procedure shows you how to set up a name for the report in the repository and select the main JRXML file that references all other elements.

**To upload the main JRXML for this example**

1. Log in to the server as an administrator and select **View > Repository**.

    !!! note "Note"

        If you log in as a user, you can upload a report unit to the server, but this example requires an administrator login to access the image resources.

1. Locate the folder where you want to add the report. For example, go to **Public > Samples > Reports**.
2. Right-click the Reports folder and select **Add Resource > JasperReport**from the context menu. The Set Up the Report page of the JasperReport wizard appears.

    !!! note "Note"

        **Add Resource** appears on the context menu only if you have write permission to the folder.

1. In **Naming**, enter the name and description of the new report and accept the generated Resource ID:

    - Name - Display the name of the report: `New Simple Report`
    - Resource ID - Permanent designation of the report object in the repository: `New_Simple_Report`
    - Description - Optional description displayed in the repository: `This is a simple example`.

1. Select **Upload a Local File** and **Browse** to &lt;js-install>/samples/reports/AllAccounts.jrxml.

    !!! note "Note"

        This example shows how to upload a JRXML file from the samples folder in the installation directory. You can also **Select a JRXML from the Repository** or **Use a blank JRXML**. On selecting the **Use a blank JRXML** option, a report unit with blank JRXML is saved after clicking **Submit**. This blank JRXML is then opened in an embedded JasperReports Web Studio, which gives you the ability to create pixel perfect reports from JasperReports Server.

In [Required Set Up Values](#adding_reports_3864650317_1133636), you can see the Set Up the Report page.

<figure markdown="span">
  ![](../../assets/content/resources/images/js-AddJasperReport-SetUp.png)
  <figcaption markdown="span">*Figure 136:* <a id="adding_reports_3864650317_1133636"></a>Required Set Up Values</figcaption>
</figure>

1. Click **Controls &amp; Resources**.

    The Controls &amp; Resources page appears. If the server detects that the report needs additional resources, then you are prompted to locate those resources.

    <figure markdown="span">
      ![](../../assets/content/resources/images/Suggested_Resources_in_the_Resources_List.png)
      <figcaption markdown="span">*Figure 137:* <a id="adding_reports_3864650317_1122038"></a>Suggested Resources in the Resources List</figcaption>
    </figure>

    A JRXML file does not embed resources, such as images. When the server uploads the JRXML, it tries to detect any missing resources. For example, the [Suggested Resources in the Resources List](#adding_reports_3864650317_1122038) shows that two image files are missing:

    - LogoLink
    - AllAccounts_Res2
