# Changes in 6.1 That May Affect Your Upgrade

## Changes to Themes

The look and feel of the JasperReports Server web interface has been redesigned to modernize the application's appearance. To accomplish this, markup and styles have been modified. As a result of these modifications, custom themes developed for the previous interface need to be updated for the new interface.

The following table lists the changes made to the user interface and describes some of the steps necessary to update custom themes in overrides_custom.css. The main changes are in the banner, body, footer, and login page. The changes to the login page are extensive. Instead of attempting to update an existing login page, you should reimplement the login page in the new default theme.

For information on developing new themes, see the *JasperReports Server Administrator Guide* and the *JasperReports Server Ultimate Guide*.

**Updating Themes in JasperReports Server 6.1**

| Element | Classname and Modifications | File | Notes |
|---|---|---|---|
| Banner | <code>.banner</code> <br><br>Give custom value to <code>height</code> | containers.css | Default value:<br>height: 32 px |
| Body | <code>#frame</code> <br><br>Set custom <code>top</code> and <code>bottom</code> values that position the body of the application between the banner and footer without overlap | containers.css | Default value: <br>top: 32 px<br>bottom: 17 px<br>This value needs to be equal to or greater than the height of <code>.banner</code><br>The bottom position needs to be adjusted only if the height of the footer is changed |
| Banner<br>Logo | <code>#logo</code> <br><br>Give custom values to height and width that match the dimensions of your logo<br>Adjust margins around the logo if needed | theme.css | Default values:<br>height: 22 px<br>width: 176 px<br>margin-top: 6 px<br>margin-right: 4 px<br>margin-bottom: 0<br>margin-left: 8 px |
| Banner <br>Main Navigation | <code>.menu.primaryNav.wrap</code> <br><br>Set height and line-height to 1 px shorter than <code>.banner</code> | containers.css | height: 31 px<br>line-height: 31 px |
| Banner<br>Main Navigation Home icon | <code>.menu.primaryNav #main&#95;home.wrap &gt; .icon</code><br>Set the height to be the same as .banner<br>Set values for width and background-position to fit your image. | containers.css | height: 32 px<br>width: 14 px<br>background-position: 0 -164 px<br>background-position: 0 -163 px (IE8-9) |
| Banner<br>Main Navigation<br>Item arrow icon | <code>.menu.primaryNav .node &gt; .wrap &gt; .icon</code><br>Set height to your desired value, with the maximum value being the same height measurement as the .banner element.<br>Set background-position and width to a value that properly displays the default or your custom image. | containers.css | height: 32 px<br>background-position: left -79 px<br>width: 11 px |
| Banner<br>Main Navigation<br>Item arrow icon | <code>.menu.primaryNav .wrap.over</code>  <br><code>.menu.primaryNav .wrap.pressed</code><br>Set background-position to a value that properly displays the default or your custom image. | containers.css | background-position is not explicitly defined. The value is cascaded from <code>.menu.primaryNav .node &gt; .wrap &gt; .icon</code><br>This only needs to be adjusted if you want a different color disclosure indicator for the pressed and over states of the main menu links. |
| Banner<br>Search container | <code>#globalSearch.searchLockup</code><br>Set the margin-top to a desired value that will vertically center it within the banner. | controls.css | margin-top: 5 px |
| Banner<br>Metadata | <code>#metalinks li</code><br>Set the line-height to the desired value that will vertically center it within the banner. | themes.css | line-height: 20 px |
| Footer | <code>#frameFooter</code><br>Set the height if you want it to be anything other than the default value. | containers.css | height: 17 px |
| Login page | Reimplement in a new theme. |   |   |
