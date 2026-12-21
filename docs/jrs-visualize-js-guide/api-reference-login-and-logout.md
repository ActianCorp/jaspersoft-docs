# API Reference - login and logout

The initialization of the script sets the authentication method and credentials you want to use for accessing JasperReports Server. You can then use the `login` and `logout` functions to manage multiple user sessions.

This chapter contains the following sections:

- Authentication Properties
- Authentication Functions
- Login With Plain Text Credentials
- Login With SSO Token
- Logging Out
- Login With Hooks
- UI for Login/Logout
- UI for Login/Logout With SSO Token
- Sharing Credentials Among Calls
- Using Visualize.js Without Authentication

## Authentication Properties

The properties argument to the visualize function has all the fields for specifying various authentication methods.

| <code>{ &quot;allOf&quot;: &#91; { &quot;$ref&quot;: &quot;BIComponentSchema.json&quot; }, { &quot;type&quot;: &quot;object&quot;, &quot;description&quot;: &quot;Authentication Properties&quot;, &quot;properties&quot;:{ &quot;url&quot;: { &quot;type&quot; : &quot;string&quot;, &quot;description&quot;: &quot;Jasper Reports Server deployment URL&quot; }, &quot;name&quot;: { &quot;type&quot; : &quot;string&quot;, &quot;description&quot;: &quot;Name of the user to authenticate&quot; }, &quot;password&quot;: { &quot;type&quot; : &quot;string&quot;, &quot;description&quot;: &quot;Password of the user to authenticate&quot; }, &quot;organization&quot;: { &quot;type&quot;: &#91;&quot;string&quot;, &quot;null&quot;&#93;, &quot;description&quot;: &quot;Organization of the user to authenticate&quot; }, &quot;locale&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Default user locale to use for this session. Can be overridden for particular user action&quot; }, &quot;timezone&quot;: { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;Default user timezone to use for this session. Can be overridden for particular user action&quot; }, &quot;token&quot; : { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;SSO authentication token. If present, then all the rest parameters are ignored&quot; }, &quot;preAuth&quot; : { &quot;type&quot;: &quot;boolean&quot;, &quot;description&quot;: &quot;Pre authentication enabled flag. If true, then authentication request is sent to base JRS URL, otherwise to {baseUrl}/j&#95;spring&#95;security&#95;check&quot; }, &quot;tokenName&quot; : { &quot;type&quot;: &quot;string&quot;, &quot;description&quot;: &quot;SSO authentication token name. Use this parameter to override default SSO token parameter name&quot; }, &quot;loginFn&quot;: { &quot;type&quot;: &quot;function&quot;, &quot;description&quot;: &quot;A function to process login&quot; }, &quot;logoutFn&quot;: { &quot;type&quot;: &quot;function&quot;, &quot;description&quot;: &quot;A function to process logout&quot; } }, &quot;required&quot;: &#91;&quot;url&quot;&#93; } &#93; }</code> |
|---|

## Authentication Functions

The Authentication module has functions for logging in and logging out.

| <code>define(function () { /&#42;&#42; &#42; @param {Object} properties - authentication properties &#42; @constructor &#42;/ function Authentication(properties){} /&#42;&#42; &#42; Performs JRS login using current Authentication instnce properties. &#42; @param {Function} callback - optional, invoked in case successful logout &#42; @param {Function} errorback - optional, invoked in case of failed logout &#42; @param {Function} always - optional, invoked always &#42; @return {Deferred} dfd - login deferred &#42;/ Authentication.prototype.run= function(callback, errorback, always){}; /&#42;&#42; &#42; Performs JRS authentication. &#42; @param {Object} properties - mandatory, contain all the required properties for the authentication &#42; @param {Function} callback - optional, invoked in case successful login &#42; @param {Function} errorback - optional, invoked in case of failed login &#42; @param {Function} always - optional, invoked always &#42; @return {Deferred} dfd - authentication deferred &#42;/ Authentication.prototype.login= function(properties, callback, errorback, always){}; /&#42;&#42; &#42; Performs JRS logout. Session is dropped. &#42; @param {Function} callback - optional, invoked in case successful logout &#42; @param {Function} errorback - optional, invoked in case of failed logout &#42; @param {Function} always - optional, invoked always &#42; @return {Deferred} dfd - logout deferred &#42;/ Authentication.prototype.logout= function(callback, errorback, always){}; return Authentication; });</code> |
|---|

There are several ways to set the user credentials, based on your environment.

## Login With Plain Text Credentials

Use the methods of the Authentication module to set the credentials and perform login and logout operations.

| <code>var authentication = new Authentication({ name:&quot;JoeUser&quot;, password:&quot;supersecret&quot;, organization:&quot;organization&#95;1&quot; locale: &quot;en&quot;, timezone: &quot;Europe/Helsinki&quot; }); authentication.run(); ... authentication.logout();</code> |
|---|

Alternatively, you can specify the username, password, organization (if required), and optional parameters in the `auth` property of the visualize object itself.

| <code>visualize({ auth: { name: &quot;JoeUser&quot;, password: &quot;supersecret&quot;, organization:&quot;organization&#95;1&quot;, timezone: &quot;Europe/Helsinki&quot; } }, function (v) { ... }, function () { alert(&quot;Unexpected error!&quot;); });</code> |
|---|

## Login With SSO Token

If you have single-sign-on (SSO) implemented and have configured JasperReports Server to use it, you can specify the SSO token in the Authentication module or Visualize.js. This example shows a token from a Central Authentication Service (CAS) server.

| <code>var authentication = new Authentication({ token: &quot;ST-40-CZeUUnGPxEqgScNbxh9l-sso-cas.prod.jaspersoft.com&quot;, }); authentication.run();</code> |
|---|

Or:

| <code>visualize({ auth : { token : &quot;ST-40-CZeUUnGPxEqgScNbxh9l-sso-cas.prod.jaspersoft.com&quot;} }, function (v){ alert(&quot;You are now logged into JasperReports Server with your SSO token.&quot;); ... }, function(err){ alert(err.message); });</code> |
|---|

Some SSO implementations require encoding, additional parameters, or both. For example, if your server is configured for pre-authentication, you could use the following example to authenticate from Visualize.js. Note that the encoded fields depend on the specifics of your pre-authentication configuration:

| <code>var t = encodeURIComponent(&quot;u=John&#124;r=Ext&#95;User&#124;o=organization&#95;1&#124;pa1=USA&#124;pa2=1&quot;); visualize({ auth: { token: t, preAuth: true, tokenName: &quot;pp&quot; } }, function (v){ ... });</code> |
|---|

If you have configured token-based pre-authentication with WebLogic Server, there is one additional setting needed for authentication to work properly with Visualize.js. Edit the file applicationContext-externalAuth-preAuth-mt.xml in the JasperReports Server web app, and remove the comments (`<!-- -->`) on the following line:

| <code>&lt;!-- &lt;property name=&quot;welcomePage&quot; value=&quot;/index.htm&quot;/&gt; --&gt;</code> |
|---|

## Logging Out

To log out and destroy the current user session, call the logout function and optionally specify any action to take when done.

| <code>visualize({ auth: { name: &quot;jasperadmin&quot;, password: &quot;jasperadmin&quot;, } }, function (v) {</code> |
|---|
| <code>... //destroy session $(&quot;#logout&quot;).click(function () { v.logout().done(function () { alert(&quot;You are now logged out of JasperReports Server.&quot;); }); }); });</code> |

## Login With Hooks

If you have external authentication providers, you can invoke their login and logout URLs. Again, there are two similar forms, one with the Authentication module, and one with the auth properties.

The functions you define for login and logout must return a deferred object and accept two arguments:

- properties – An object that contains all the required authentication properties.
- request – A request function your function can use to perform authentication from a website.

| <code>var authentication = new Authentication({ name:&quot;JoeUser&quot;, password:&quot;supersecret&quot;, loginFn: function(properties, request){ return request({url: &quot;http://auth.example.com?username=&quot; + properties.name + &quot;&amp;password=&quot; + properties.password}); }, logoutFn: function(properties, request){ return request({url: &quot;http://auth.example.com/logout&quot;}); } }); authentication.run(); ... authentication.logout();</code> |
|---|

Or:

| <code>visualize({ auth: { name: &quot;jasperadmin&quot;, password: &quot;jasperadmin&quot;, loginFn: function (properties, request) { // Use a customLogin function to authenticate // It must be on the same domain: &#x27;request&#x27; works only with JRS instance alert(&quot;Sending custom login request to &#x27;http://bi.example.com/customLogin&#x27;&quot;); return request({ url: &quot;http://bi.example.com/customLogin?username=&quot; + properties.name + &quot;&amp;password=&quot; + properties.password }); }, logoutFn: function (properties, request) { // Use a customLogout function to destroy the session // It must be on the same domain: &#x27;request&#x27; works only with JRS instance alert(&quot;Sending custom logout request to &#x27;http://bi.example.com/customLogout&#x27;&quot;); return request({ url: &quot;http://bi.example.com/customLogout&quot; }); } } }, function (v) { ... });</code> |
|---|

## UI for Login/Logout

You can define IDs (`#name`) with listeners that perform login and logout functions. In your HTML, you can then assign these IDs to the appropriate buttons or links.

| <code>visualize( function(v){ $(&quot;#selected&#95;resource&quot;).change(function () { $(&quot;#container&quot;).html(&quot;&quot;); createReport($(&quot;#selected&#95;resource&quot;).val(), v); });</code> |
|---|
| <code>$(&quot;#login&quot;).click(function(){ v.login(getAuthData()).done(function(){ createReport($(&quot;#selected&#95;resource&quot;).val(),v); showMessage(&quot;.success&quot;); }).fail(function(){showMessage(&quot;.error&quot;);}); }); $(&quot;#logout&quot;).click(function(){ v.logout().done(function(){showMessage(&quot;.logout&quot;);}); }); $(&#x27;:disabled&#x27;).prop(&#x27;disabled&#x27;, false); } ); //create and render report to specific container function createReport(uri, v) { v(&quot;#container&quot;).report({ resource: uri, error: function (err) { alert(err.message); } }); }; function showMessage(selector){ $(&quot;.message&quot;).hide(); $(selector).show(); }; function getAuthData(){ return {name: $(&quot;#j&#95;username&quot;).val(), password: $(&quot;#j&#95;password&quot;).val(), organization:$(&quot;#orgId&quot;).val(), locale:$(&quot;#userLocale&quot;).val(), timezone:$(&quot;#userTimezone&quot;).val() } };</code> |

## UI for Login/Logout With SSO Token

The code is slightly different if you have a login/logout UI and use SSO tokens. Note that the logout uses the `.always` event instead of `.done`.

| <code>visualize( function(v){ $(&quot;#selected&#95;resource&quot;).change(function () { $(&quot;#container&quot;).html(&quot;&quot;); createReport($(&quot;#selected&#95;resource&quot;).val(), v); }); $(&quot;#login&quot;).click(function(){ v.login(getAuthData()).done(function(){ createReport($(&quot;#selected&#95;resource&quot;).val(),v); showMessage(&quot;.success&quot;); }).fail(function(){showMessage(&quot;.error&quot;);}); });</code> |
|---|
| <code>$(&quot;#logout&quot;).click(function(){ v.logout().always(function(){showMessage(&quot;.logout&quot;);}); }); $(&#x27;:disabled&#x27;).prop(&#x27;disabled&#x27;, false); } ); //create and render report to specific container function createReport(uri, v) { v(&quot;#container&quot;).report({ resource: uri, error: function (err) { alert(err.message); } }); }; function showMessage(selector){ $(&quot;.message&quot;).hide(); $(selector).show(); }; function getAuthData(){ return {token: $(&quot;#token&quot;).val()}; };</code> |

## Sharing Credentials Among Calls

Use the `visualize.config` function to define and store authentication credentials. It uses the same `auth` structure as the `visualize` function. You can then create several containers with separate calls to `visualize`, using the common credentials.

| <code>visualize.config({ auth: { name: &quot;jasperadmin&quot;, password: &quot;jasperadmin&quot;, organization:&quot;organization&#95;1&quot;, timezone: &quot;Europe/Helsinki&quot; } }); visualize(function (v) { v(&quot;#container1&quot;).report({ resource: &quot;/public/Samples/Reports/06g.ProfitDetailReport&quot;, error: function (err) { alert(err.message); } }); });</code> |
|---|
| <code>visualize(function (v) { v(&quot;#container2&quot;).report({ resource: &quot;/public/Samples/Reports/State&#95;Performance&quot;, error: function (err) { alert(err.message); } }); });</code> |

## Using Visualize.js Without Authentication

Internally, Visualize.js uses the REST API to authenticate and interact with the server. However, the REST client receives and reuses the JSESSIONID cookie that identifies it as authenticated, which is also the same cookie used in regular browser clients. Therefore, users who access the JasperReports Server web app UI and use the same browser to run a visualize.js client before their session expires don't need to authenticate in visualize.js.

If your visualize.js solution includes other browser windows or other authenticated REST calls, then you can simplify your visualize.js and remove the authentication:

| <code>// This assumes that authentification was made somehow prior visualize(function (v) { //do what you usally do with &#x27;v&#x27; console.log(v); });</code> |
|---|
