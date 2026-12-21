# Setting the Secure Flag on Cookies

JasperReports Server uses cookies in several ways:

- `userTimezone` and `userLocale` to store user settings.
- Other UI settings such as "Recently Viewed Resources" and "Popular Resources" on the home page and data source page history. The cookie names for those resources are homePageRecentlyViewedResourcesExpandableListState, homePagePopularLinksExpandableListState, and DataSourceControllerHistory.

The JSESSIONID cookie is managed by the application server, so its security setting depends on your app server configuration.

Jaspersoft does not set the secure flag on these cookies because we do not want to force you to use secure connections. If you want all cookies to be secure, you must customize the source files that create the cookies. This requires the source code distribution and recompiling and building the server app, as described in the *JasperReports Server Source Build Guide*.

To customize JasperReports Server so cookies are sent only via secure connections:

1. For the time zone and locale cookies, open the following file to edit:

    jasperserver-war-jar\\src\\main\\java\\com\\jaspersoft\\jasperserver\\war\\UserPreferencesFilter.java
2. Locate the following code in two locations, one for each cookie, and add the middle line to both:

    ```
    cookie.setMaxAge(cookieAge);
    cookie.setSecure(true); /* requires HTTPS */
    ...
    httpOnlyResponseWrapper.addCookie(cookie);
    ```

    For more information, see the JavaDoc for the [setSecure](http://docs.oracle.com/javaee/5/api/javax/servlet/http/Cookie.html#setSecure%28boolean%29) method on the `javax.servlet.http.Cookie` class.
3. For the cookies set in JavaScript (homePageRecentlyViewedResourcesExpandableListState and homePagePopularLinksExpandableListState), edit the following file:

    1. jasperserver-war\\src\\main\\webapp\\scripts\\home\\util\\cookie.js
4. Locate the following line:

    `document.cookie = updatedCookie;`

    Modify the line as follows:

    `document.cookie = updatedCookie + ";secure;";`
5. Edit the following file:

    jasperserver-war\\src\\main\\webapp\\scripts\\runtime_dependencies\\jrs-ui\\src\\utils.common.js
6. Located the following line:

    `return _.template('{{- name}}={{- value}}; expires={{- expires}}; path=/;')`

    Modify the line as follows:

    `return _.template('{{- name}}={{- value}}; expires={{- expires}}; path=/;secure;')`
7. To redeploy the JavaScript files, you need to optimize and implement them as described in the section "Customizing JavaScript Files" in the JasperReports Server Ultimate Guide. The optimized scripts are the ones that are served by JasperReports Server by default.
8. Recompile, rebuild, and redeploy the JasperReports Server application.

    This acts only on the cookies. Providing a secure connection is up to the client application, usually by configuring and establishing an HTTPS connection, as described in [Enabling SSL in Tomcat](enabling-ssl-in-tomcat.md). If no secure connection is established, the cookies with the secure flag will not be sent and user settings will not take effect.
