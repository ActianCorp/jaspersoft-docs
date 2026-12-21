# Using Edge in Jaspersoft Studio Window Builds

The following section describes how to use the latest available version of the Microsoft Edge browser in Jaspersoft Studio Windows builds.

Eclipse (and its associated products) can use Edge by properly configure some information in the startup configuration file and/or via code.

To configure your Jaspersoft Studio installation to work with Microsoft Edge, perform the following:

1. Download the Microsoft Edge WebView2 Runtime from [https://developer.microsoft.com/en-us/microsoft-edge/webview2/](https://developer.microsoft.com/en-us/microsoft-edge/webview2/). The recommended option is "Fixed version" x64.
2. Unpack the downloaded package to your local directory using a tool such as 7-zip, or the following command:

| <code>expand Microsoft.WebView2.FixedVersionRuntime.&lt;VERSION&gt;.x64.cab -F:&#42; C:&#92;&lt;TARGET&#95;DIR&gt;</code> |
|---|

3. Edit the `Jaspersoft Studio Professional.ini` file appending the following two Java properties (replace with the proper WebView file location):

| <code>-Dorg.eclipse.swt.browser.DefaultType=edge-Dorg.eclipse.swt.browser.EdgeDir=C:&#92;&#92;dev&#92;&#92;webview</code> |
|---|

If the Edge browser configuration is missing, the following warning is displayed in the bottom toolbar of the JRXML editor.

`Edge browser engine is not setup. HTML and JRIO Preview will not work fine`.
