# Changes in 7.5 That May Affect Your Upgrade

## Driver Updates

In the 7.5 release, the Simba JDBC drivers for Spark and Impala have been updated. By default, the new release supports the new JDBC drivers, and the old drivers cannot be used. You should update your data sources to use the new driver. For more information, see the JasperReports Server Administrator Guide.

| ![](../images/warning-icon-ns-28x28-7c0920.png) | The drivers have been replaced due to vulnerabilities from third-party libraries. Update your data sources to use the new drivers. |
|---|---|

### Using the Old Impala Driver

If you want to continue using the Impala driver that was previously available from the community website, modify the install as described below.

Add the following files to the &lt;js-install&gt;/WEB-INF/lib directory:

- Curator-client-2.6.0.jar
- Curator-framework-2.6.0.jar
- Curator-recipes-2.6.0.jar
- Hive-metastore-1.2.2.jar
- Hive-service-1.2.2.jar
- Impala-jdbc4-1.0.44.1055.jar
- Libfb303-0.9.3.jar

If you do not add the files listed, data sources that use the old Impala driver causes errors when running reports that rely on them.

### Using the Old Spark Driver

If you want to continue using the Spark driver that was previously available from the community website, modify the install as described below.

Add the following files to the &lt;js-install&gt;/WEB-INF/lib directory:

- Curator-client-2.6.0.jar
- Curator-framework-2.6.0.jar
- Curator-recipes-2.6.0.jar
- Hive-metastore-1.2.2.jar
- Hive-service-1.2.2.jar
- Spark-jdbc4-1.1.1.1001.jar
- Libfb303-0.9.3.jar

If you do not add the files listed, data sources that use the old Spark driver causes errors when running reports that rely on them.

## Changes to the Jaspersoft MongoDB Query Language

The Jaspersoft MongoDB Query Language has been updated to reflect changes in the MongoDB driver:

- All aggregate commands must be updated to the new API-driven query syntax.
- All other command-driven queries (queries that use `runCommand`) are deprecated. If you want to use your queries in a future release, you should update them to the new syntax.

See the [language reference](http://community.jaspersoft.com/wiki/jaspersoft-mongodb-query-language) for more information.

## Encryption Keys

JasperReports Server 7.5 streamlines how it manages the encryption keys it uses to protect sensitive data inside and outside of the server. There is no more any need to configure the encryption keys because all keys are generated automatically during the installation and stored in a central keystore. The keys are used transparently whenever the server stores passwords internally or exports sensitive data. And as long as the same user performs the upgrade, the upgrade scripts have access to the same keys in the keystore.

The new keys are backward compatible with the default keys from previous servers. However, there are possible cases when you need to manage keys during an upgrade. For example, if you do not have access to the user who installed the 7.5 instance, you may not be able to access the keystore anymore.

If you are in this situation, you should plan your upgrade as follows:

1. Before starting, back up your original 7.5 server.
2. Then export everything from your running 7.5 server with the following command:

| <code>cd &lt;js-install-7.5&gt;/buildomatic js-export.sh --everything --output-zip js-7.5-export.zip --genkey</code> |
|---|

This encrypts the export with the key that is displayed on the console output:

| <code>Secret Key: 0xb1 0x44 0x72 0x0a 0xe9 0x5b 0x39 0xf5 0x87 0x5c 0xa9 0x1b 0x99 0x9d 0x14 0x4c Key Alias (UUID): 9e41cd54-31da-43aa-84c2-638a7d0b47b8</code> |
|---|

3. Proceed with the upgrade and installation of the new server, but without migrating your data.
4. Import the key into your upgraded server with the following command.

| <code>./js-import.sh --input-key &quot;0xb1 0x44 0x72 0x0a 0xe9 0x5b 0x39 0xf5 0x87 0x5c 0xa9 0x1b 0x99 0x9d 0x14 0x4c&quot; --keyalias 9e41cd54-31da-43aa-84c2-638a7d0b47b8 --keyalg AES --keypass NewKeyPassword</code> |
|---|

5. Proceed with the migration of your data to the upgraded server, or manually import your catalog to the upgraded server. As the data is imported, it is decrypted with the given key, and re-encrypted with the server's new keys.
6. Once the server is ready for production, back up your data and the new keystore once again.

For more information and procedures for importing keys, see the *JasperReports Server Security Guide*.

## Theme Changes

The look and feel of the JasperReports Server web interface has been redesigned to modernize the application's appearance. To accomplish this, markup and styles have been modified. As a result of these modifications, custom themes developed for the previous interface need to be updated for the new interface. The main changes are in the banner, body, and home page.

The following table lists the changes made to the user interface, except for the changes to the home page. The changes to the home page are extensive. Instead of attempting to update an existing home page, you should reimplement the home page in the new default theme.

If you have not customized the user interface, these changes do not affect you.

### Banner

| Element | Classname and Modifications | File | Notes |
|---|---|---|---|
| Banner | <code>.banner</code><br>Changed <code>background-color</code>, <code>font-family</code> and <code>height</code>. | containers.css | Default value:<br><code>background-color: #062e79</code> <br><code>font-family: source&#95;sans&#95;proregular</code> <br><code>height: 40px</code> |
| Body | <code>#frame</code><br>Changed the <code>top</code> value to fit the body of the application between the banner and footer without overlap. | containers.css | Default value:<br><code>top: 40px</code> |
| Banner Logo | <code>#logo</code><br>Changed <code>width</code> and <code>height</code>.<br>Responsive behavior was added to the banner. There is now a breakpoint at which the logo shrinks in size (1100 px) and a breakpoint at which it becomes hidden (980 px). | theme.css | Default values:<br><code>height: 23px</code> <br><code>width: 200px</code><br>Breakpoint from 981-1100 px:<br><code>width: 150px</code><br>980 px and below:<br><code>display: none</code> |
| Banner Main Navigation home icon | <code>.menu.primaryNav #main&#95;home .wrap &gt; .icon</code><br>New sprites for <code>background-image</code>: one for standard-resolution displays and one for high-resolution displays. | containers.css | Default value:<br><code>background-image: url(images/banner&#95;icons&#95;sprite@1x.png)</code><br>High-resolution value:<br><code>background-image: url(images/banner&#95;icons&#95;sprite@2x.png)</code> |
| Banner Main Navigation Item text | <code>.menu.primaryNav .wrap</code><br>Enlarged <code>font-size</code>. Changed <code>height</code> and <code>line-height</code> to be 1 px shorter than <code>.banner</code>. | containers.css | Default values:<br><code>font-size: 14pxheight: 39px</code> <br><code>line-height: 39px</code> |
| Banner Main Navigation Item arrow icon | <code>.menu.primaryNav .node &gt; .wrap &gt; .icon</code><br>New sprites for <code>background-image</code>: one for standard-resolution displays and one for high-resolution displays. Changed <code>height</code> of icon container. | containers.css | Default values:<br><code>background-image: url(images/disclosure&#95;icons&#95;sprite@1x.png)</code> <br>height: <code>16 px</code><br>High-resolution value:<br><code>background-image: url(images/disclosure&#95;icons&#95;sprite@2x.png)</code> |
| Banner Metadata container | #metalinks<br>Changed <code>height</code> to be 1 px shorter than <code>.banner</code>. Increased <code>margin-right</code> to accommodate search box.<br>With the addition of responsive behavior, the <code>margin-right</code> value changes at certain breakpoints to accommodate a smaller search box. | theme.css | Default values:<br>height: <code>39px</code><br>margin-right: 270 px<br>Breakpoint from 821-1100 px:<br><code>margin-right: 200px</code><br>Breakpoint from 751-820 px:<br><code>margin-right: 140px</code> |
| Banner Metadata text | <code>#metalinks li</code><br>Enlarged <code>font-size</code>. Increased <code>line-height</code> to vertically center text in the banner. | theme.css | Default values:<br>font-size: <code>14 px</code><br>line-height: <code>39 px</code> |
| Banner Search container | <code>#globalSearch.control.searchLockup</code><br>Increased <code>width</code> of container.<br>Responsive behavior was added to the banner. There are now breakpoints at which the search container shrinks in width and a breakpoint at which it becomes hidden. | controls.css | Default value:<br><code>width: 250px</code><br>Breakpoint from 821-1100 px:<br><code>width: 180px</code><br>Breakpoint from 751-820 px:<br><code>width: 100px</code><br>750 px and below:<br><code>display: none</code> |
| Banner Search input wrapper | <code>#globalSearch.control.searchLockup &gt; .wrap</code><br>Increased <code>height</code> of input wrapper. | controls.css | Default values:<br>height: 28 px |
| Banner Search input | <code>#globalSearch.control.searchLockup &gt; .wrap &gt; input&#91;type=text&#93;</code><br>Responsive behavior was added to the banner. There are now breakpoints at which the search input shrinks in width and a breakpoint at which it becomes hidden. | controls.css | Default value:<br><code>width: 200px</code><br>Breakpoint from 821-1100 px:<br><code>width: 130px</code><br>Breakpoint from 751-820 px:<br><code>width: 80px</code><br>750 px and below:<br><code>display: none</code> |
| Banner Search button icon | <code>#globalSearch .button.search</code><br>New sprites for <code>background-image</code>: one for standard-resolution displays and one for high-resolution displays. | controls.css | Default value:<br><code>background-image: url(images/search&#95;icons&#95;sprite@1x.png)</code><br>High-resolution value:<br><code>background-image: url(images/search&#95;icons&#95;sprite@2x.png)</code> |

### Ad Hoc Designer

Extensive changes have been made to the look and feel of the Ad Hoc Designer. Although there are too many changes to document fully, the following table lists the basic elements that have changed.

| Element | Classname and Modifications | File | Notes |
|---|---|---|---|
| Page Title | <code>#display &gt; .column.decorated &gt; .content &gt; .header</code><br>This element has been removed and replaced with the new <code>.pageHeader</code> element. | pages.css | <br> |
| Data and Filters Panel Headers | <code>#designer .column.decorated &gt; .content &gt; .header</code><br>Removed bottom border, changed background-color, and increased <code>height</code>. | pageSpecific.css | Default values:<br><code>background-color: #d6d5d5</code> <br><code>border-bottom: 0</code> <br><code>height: 32px</code> |
| Data and Filters Panel Headers Title Text | <code>#designer .column.decorated &gt; .content &gt; .header &gt; .title</code><br>Changed <code>color</code> and <code>font-family</code>. Increased <code>font-size</code> and <code>line-height</code>. | pageSpecific.css | Default values:<br><code>color: #333333</code><br><code>font-family: source&#95;sans&#95;proregularfont-size: 15pxline-height: 32px</code> |
| Panel Minimize Button | <code>#designer .button.minimize</code><br>New sprites for <code>background-image</code>: one for standard-resolution displays and one for high-resolution displays. Changed <code>height</code> and <code>width</code>. Added a <code>background-color</code>.<br> | pageSpecific.css | Default values:<br><code>background-color: #999999background-image: url(images/disclosure&#95;indicators&#95;icons&#95;sprite@1x.png)height: 32pxwidth: 14px</code><br>High-resolution value:<br><code>background-image: url(images/disclosure&#95;indicators&#95;icons&#95;sprite@2x.png)</code> |
| Panel Options Button<br>Panel Section Options Button | <code>.header &gt; .button.mutton,#filter-container .title .button.mutton</code><br>New sprites for <code>background-image</code>: one for standard-resolution displays and one for high-resolution displays. Changed <code>height</code> and <code>width</code>. | pageSpecific.css | Default values:<br><code>background-image: url(images/disclosure&#95;indicators&#95;icons&#95;sprite@1x.png)height: 32pxwidth: 22px</code><br>.<br>High-resolution value:<br>background-image: url(images/disclosure_indicators_icons_sprite@2x.png) |
| Panel Section Headers | <code>#designer #availableFields .dimension .header</code>,<br><code>#designer #availableFields .measure .header,#level-container .pod-header,#filter-container .header,#expression-container .header</code><br>Changed <code>background-color</code> and <code>font-family</code>, increased <code>height</code>, and removed the bottom border. | pageSpecific.css | Default values:<br><code>background-color: #ebebebborder-bottom: nonefont-family: source&#95;sans&#95;proregularheight: 32px</code> |
| Toolbar | <code>#designer .toolbar</code><br>Increased <code>height</code>. | pageSpecific.css | Default values:<br><code>height: 32px</code> |
| Toolbar Buttons | <code>button.capsule</code><br>Increased <code>width</code>. | buttons.css | Default value:<br><code>width: 32px</code> |
| Toolbar Buttons with down arrow | <code>button.capsule.mutton</code><br>Increased <code>width</code>. | buttons.css | Default value:<br><code>width: 36px</code> |
| Toolbar Button Icons | <code>.button.capsule .indicator</code><br>New sprites for <code>background-image</code>: one for standard-resolution displays and one for high-resolution displays. | pageSpecific.css | Default values:<br><code>background-image: url(images/disclosure&#95;indicators&#95;icons&#95;sprite@1x.png)</code><br>.<br>High-resolution value:<br><code>background-image: url(images/disclosure&#95;indicators&#95;icons&#95;sprite@2x.png)</code> |

### Report Viewer

Changes have been made to the general look and feel of the Report Viewer. The following table lists the basic elements that have changed.

| Element | Classname and Modifications | File | Notes |
|---|---|---|---|
| Page Title | <code>#reportViewer #reportViewFrame &gt; .content &gt; .header</code><br>This element has been removed and replaced with the new <code>.pageHeader</code> element. | pages.css | <br> |
| Toolbar | <code>#reportViewer .toolbar</code><br>Increased <code>height</code>. | pageSpecific.css | Default value:<br><code>height: 32px</code> |
| Toolbar Buttons Container | <code>#reportViewer .toolbar &gt; .buttonSet</code><br>Increased <code>height</code>. | pageSpecific.css | Default value:<br><code>height: 31px</code> |
| Toolbar Button Icons | <code>#designer .toolbar .button .icon</code><br>New sprites for <code>background-image</code>: one for standard-resolution displays and one for high-resolution displays. | pageSpecific.css | Default values:<br><code>background-image: url(images/button&#95;action&#95;icons&#95;sprite@1x.png)</code><br>.<br>High-resolution value:<br><code>background-image: url(images/button&#95;action&#95;icons&#95;sprite@2x.png)</code> |
| Options Panel Header | <code>#reportViewer #inputControlsForm &gt; .content &gt; .header</code><br>Removed bottom border, changed background-color, and increased <code>height</code>. | pageSpecific.css | Default values:<br><code>background-color: #d6d5d5border-bottom: 0</code> <br><code>height: 32px</code> |
| Options Panel Header Title Text | <code>#reportViewer #inputControlsForm &gt; .content &gt; .header &gt; .title</code><br>Changed <code>color</code> and <code>font-family</code>. Increased <code>font-size</code> and <code>line-height</code>. | pageSpecific.css | Default values:<br><code>color: #333333</code><br><code>font-family: source&#95;sans&#95;proregularfont-size: 15pxline-height: 32px</code> |
| Options Panel Minimize Button | <code>#reportViewer #inputControlsForm .button.minimize</code><br>New sprites for <code>background-image</code>: one for standard-resolution displays and one for high-resolution displays. Changed <code>height</code> and <code>width</code>. Added a <code>background-color</code>.<br> | pageSpecific.css | Default values:<br><code>background-color: #999999background-image: url(images/disclosure&#95;indicators&#95;icons&#95;sprite@1x.png)height: 32pxwidth: 14px</code><br>.<br>High-resolution value:<br><code>background-image: url(images/disclosure&#95;indicators&#95;icons&#95;sprite@2x.png)</code> |

### Dashboard Designer

Extensive changes have been made to the look and feel of the Dashboard Designer. Although there are too many changes to document fully, the following table lists the basic elements that have changed.

| Element | Classname and Modifications | File | Notes |
|---|---|---|---|
| Page Title | <code>.column.decorated &gt; .content &gt; .header</code><br>This element has been removed and replaced with the new <code>.pageHeader</code> element. | pages.css | <br> |
| Available Content Panel Header | <code>.dashboardDesigner .column.decorated &gt; .content &gt; .header</code><br>Removed bottom border, changed background-color, and increased <code>height</code>.<br> | designer.css | Default values:<br><code>background-color: #d6d5d5border-bottom: 0</code> <br><code>height: 32px</code> |
| Available Content Panel Header Title | <code>#display.dashboardDesigner .column.decorated &gt; .content &gt; .header &gt; .title</code><br>Changed <code>color</code> and <code>font-family</code>. Increased <code>font-size</code> and <code>line-height</code>. | designer.css | Default values:<br><code>color: #333333</code> <br><code>font-family: source&#95;sans&#95;proregular</code> <br><code>font-size: 15px</code> <br><code>line-height: 32px</code> |
| Available Content Panel Minimize Button | <code>.dashboardDesigner .button.minimize</code><br>New sprites for <code>background-image</code>: one for standard-resolution displays and one for high-resolution displays. Changed <code>height</code> and <code>width</code>. Added a <code>background-color</code>.<br> | designer.css | Default values:<br><code>background-color: #999999background-image: url(images/disclosure&#95;indicators&#95;icons&#95;sprite@1x.png)height: 32pxwidth: 14px</code><br>High-resolution value:<br><code>background-image: url(images/disclosure&#95;indicators&#95;icons&#95;sprite@2x.png)</code> |
| Available Content Panel Section Headers | <code>.dashboardDesigner .dashboardSidebar .panel.collapsiblePanel &gt; .header</code><br>Removed bottom border and increased <code>height</code>. Changed <code>background-color</code> and <code>font-family</code>. | designer.css | Default values:<br><code>background-color: #ebebebborder-bottom: nonefont-family: source&#95;sans&#95;proregularheight: 32px</code> |
| Available Content Panel Section Headers Title | <code>.dashboardDesigner .dashboardSidebar .panel.collapsiblePanel &gt; .header &gt; .title</code><br>Changed <code>color</code>. Increased <code>font-size</code>, height, and <code>line-height</code>. | designer.css | Default values:<br><code>color: #333333</code> <br><code>font-size: 13pxheight: 32px</code> <br><code>line-height: 33px</code> |
| Available Content Panel Section Headers Toggle Button | <code>.dashboardDesigner .collapsiblePanel &gt; .header &gt; .buttonIconToggle</code><br>New sprites for <code>background-image</code>: one for standard-resolution displays and one for high-resolution displays. Increased <code>height</code> and <code>width</code>. | designer.css | Default values:<br><code>background-image: url(images/disclosure&#95;indicators&#95;icons&#95;sprite@1x.png)height: 32pxwidth: 22px</code><br>.<br>High-resolution value:<br>background-image<code>: url(images/disclosure&#95;indicators&#95;icons&#95;sprite@2x.png)</code> |
| Available Content Panel Section Options Button | <code>.header &gt; .button.mutton</code><br>New sprites for <code>background-image</code>: one for standard-resolution displays and one for high-resolution displays. Increased <code>height</code> and <code>width</code>. | containers.css | Default values:<br><code>background-image: url(images/disclosure&#95;indicators&#95;icons&#95;sprite@1x.png)height: 32pxwidth: 22px</code><br>.<br>High-resolution value:<br><code>background-image: url(images/disclosure&#95;indicators&#95;icons&#95;sprite@2x.png)</code> |
| Dashboard Canvas | <code>.dashboardCanvas &gt; .content &gt; .body</code><br>Changed <code>background-color</code>. | canvas | Default values:<br><code>background-color: #ffffff</code> |
