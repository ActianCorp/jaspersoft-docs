---
title: "Theme Migration in 6 1 pubs friendly layout"
---

# Changes in 6.1 That May Affect Your Upgrade

## Changes to Themes

The look and feel of the JasperReports Server web interface has been redesigned to modernize the application's appearance. To accomplish this, markup and styles have been modified. As a result of these modifications, custom themes developed for the previous interface need to be updated for the new interface.

The following table lists the changes made to the user interface and describes some of the steps necessary to update custom themes in overrides_custom.css. The main changes are in the banner, body, footer, and login page. The changes to the login page are extensive. Instead of attempting to update an existing login page, you should reimplement the login page in the new default theme.

For information on developing new themes, see the *JasperReports Server Administrator Guide* and the *JasperReports Server Ultimate Guide*.

**Updating Themes in JasperReports Server 6.1**

<table markdown="1">
<tr>
<th markdown="span">Element</th>
<th markdown="span">Classname and Modifications</th>
<th markdown="span">File</th>
<th markdown="span">Notes</th>
</tr>
<tr>
<td markdown="span">Banner</td>
<td markdown="span">`.banner` <br><br>Give custom value to `height`</td>
<td markdown="span">containers.css</td>
<td markdown="span">Default value:<br>height: 32 px</td>
</tr>
<tr>
<td markdown="span">Body</td>
<td markdown="span">`#frame` <br><br>Set custom `top` and `bottom` values that position the body of the application between the banner and footer without overlap</td>
<td markdown="span">containers.css</td>
<td markdown="span">Default value: <br>top: 32 px<br>bottom: 17 px<br>This value needs to be equal to or greater than the height of `.banner`<br>The bottom position needs to be adjusted only if the height of the footer is changed</td>
</tr>
<tr>
<td markdown="span">Banner<br>Logo</td>
<td markdown="span">`#logo` <br><br>Give custom values to height and width that match the dimensions of your logo<br>Adjust margins around the logo if needed</td>
<td markdown="span">theme.css</td>
<td markdown="span">Default values:<br>height: 22 px<br>width: 176 px<br>margin-top: 6 px<br>margin-right: 4 px<br>margin-bottom: 0<br>margin-left: 8 px</td>
</tr>
<tr>
<td markdown="span">Banner <br>Main Navigation</td>
<td markdown="span">`.menu.primaryNav.wrap` <br><br>Set height and line-height to 1 px shorter than `.banner`</td>
<td markdown="span">containers.css</td>
<td markdown="span">height: 31 px<br>line-height: 31 px</td>
</tr>
<tr>
<td markdown="span">Banner<br>Main Navigation Home icon</td>
<td markdown="span">`.menu.primaryNav #main_home.wrap > .icon`<br>Set the height to be the same as .banner<br>Set values for width and background-position to fit your image.</td>
<td markdown="span">containers.css</td>
<td markdown="span">height: 32 px<br>width: 14 px<br>background-position: 0 -164 px<br>background-position: 0 -163 px (IE8-9)</td>
</tr>
<tr>
<td markdown="span">Banner<br>Main Navigation<br>Item arrow icon</td>
<td markdown="span">`.menu.primaryNav .node > .wrap > .icon`<br>Set height to your desired value, with the maximum value being the same height measurement as the .banner element.<br>Set background-position and width to a value that properly displays the default or your custom image.</td>
<td markdown="span">containers.css</td>
<td markdown="span">height: 32 px<br>background-position: left -79 px<br>width: 11 px</td>
</tr>
<tr>
<td markdown="span">Banner<br>Main Navigation<br>Item arrow icon</td>
<td markdown="span">`.menu.primaryNav .wrap.over` <br>`.menu.primaryNav .wrap.pressed`<br>Set background-position to a value that properly displays the default or your custom image.</td>
<td markdown="span">containers.css</td>
<td markdown="span">background-position is not explicitly defined. The value is cascaded from `.menu.primaryNav .node > .wrap > .icon`<br>This only needs to be adjusted if you want a different color disclosure indicator for the pressed and over states of the main menu links.</td>
</tr>
<tr>
<td markdown="span">Banner<br>Search container</td>
<td markdown="span">`#globalSearch.searchLockup`<br>Set the margin-top to a desired value that will vertically center it within the banner.</td>
<td markdown="span">controls.css</td>
<td markdown="span">margin-top: 5 px</td>
</tr>
<tr>
<td markdown="span">Banner<br>Metadata</td>
<td markdown="span">`#metalinks li`<br>Set the line-height to the desired value that will vertically center it within the banner.</td>
<td markdown="span">themes.css</td>
<td markdown="span">line-height: 20 px</td>
</tr>
<tr>
<td markdown="span">Footer</td>
<td markdown="span">`#frameFooter`<br>Set the height if you want it to be anything other than the default value.</td>
<td markdown="span">containers.css</td>
<td markdown="span">height: 17 px</td>
</tr>
<tr>
<td markdown="span">Login page</td>
<td colspan="3" markdown="span">Reimplement in a new theme.</td>
</tr>
</table>
