# Configuring Report Thumbnails

The JasperReports Server REST API has the ability to generate and export thumbnail images (small preview images) of reports and dashboards. The JasperMobile apps for Android and iOS use this feature to display small tiles with the report or dashboard image.

For more information about the REST API, see the *JasperReports Server REST API Reference*.

By default, report thumbnails are not active. If you use the JasperMobile apps with your server, you should turn on the report thumbnails:

| Report Thumbnails |   |
|---|---|
| Configuration File |   |
| .../WEB-INF/js.spring.properties |   |
| Property | Description |
| <code>property.reportThumbnailServiceEnabled=false</code> | When this property is set to <code>true</code>, JasperReports Server generates and sends report thumbnails in response to REST API requests. When it is set to <code>false</code>, report thumbnails are not generated. The default is false. |
