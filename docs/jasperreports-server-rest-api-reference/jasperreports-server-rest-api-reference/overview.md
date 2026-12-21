---
title: "REST API Overview"
---

# REST API Overview

The JasperReports Server REST API is an Application Programming Interface that follows the guidelines of REpresentational State Transfer design to allow client application to interact with the server through the HTTP protocol. With a few exceptions, the REST API allows clients to interact with all features of the server, such as running, exporting, and scheduling reports, reading and writing resources in the repository, and managing organizations, roles, and users. The REST API requires credentials for every operation and enforces the same permissions and administrator restrictions as the server's user interface.

Client applications send requests to named URLs that are called services. A service provides several operations on a feature, for example the roles service lists the roles in an organization, gives the properties and members of a role, writes new roles, updates existing roles, and deletes roles. This chapter lists all the services of the current REST API. The other chapters of this API Reference each describe one of the services.

In order to describe resources and objects in the server, the REST API sends and receives data structures called descriptors. Most services support descriptors in both XML (eXtensible Markup Language) and JSON (JavaScript Object Notation). The descriptors are specific to each service, and are defined in the corresponding chapter of this reference. Descriptors are usually sent and received in the body of HTTP requests and responses, so your client application usually relies on further APIs to handle the HTTP communications.

Historically, the REST API is considered a web service, and JasperReports Server provided several other web services. The current REST API is the second version and all services use the `rest_v2/` prefix. The first REST API with the `rest/` prefix and the earlier SOAP API (Simple Object Access Protocol) are deprecated and no longer maintained. Although the server might still respond to deprecated services, they are not updated for new features of the server and are never garanteed to succeed or be accurate. For completeness, the deprecated service names are listed at the end of this chapter.

This chapter includes the following sections:

- [List of Services](#List_of_Services)
- [Sending REST Requests from a Browser](#Sending_REST_Requests_from_a_Browser)
- [HTTP Response Codes](#HTTP_Response_Codes)
- [Deprecated Web Services](#Deprecated_Web_Services)

## <a id="List_of_Services"></a>List of Services

The REST API of JasperReports Server responds to HTTP requests from client applications, in particular the following methods (sometimes called verbs):

- GET to list, search and acquire information about server resources.
- POST to create new resources and execute reports.
- PUT to modify existing resources.
- DELETE to remove resources.

As with any RESTful service, not all methods (GET, PUT, POST, and DELETE) are supported on every service. The URLs usually include a path to the resource being acted upon, as well as any parameters that are accepted by the method. For example, to search for input control resources in the repository, your application would send the following HTTP request:

GET `http://<host>:<port>/jasperserver[-pro]/rest_v2/resources?type=inputControl`

In all URLs in this API Reference:

- `<host>` is the name of the computer hosting JasperReports Server
- `<port>` is the port you specified during installation
- `jasperserver[-pro]` indicates that the service is available in both Community and Commercial editions.
- `jasperserver-pro` indicates that the service is available only in Commercial editions.
- The context name (by default jasperserver or jasperserver-pro) may be customized in your specific installation of JasperReports Server

The REST services are available at the following URLs:

**REST API Services and URLs**

<table markdown="1">
<tr>
<td markdown="span">Web Service</td>
<td markdown="span">URLs</td>
</tr>
<tr>
<td markdown="span">Login (optional)</td>
<td markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/login`<br>`http://<host>:<port>/jasperserver[-pro]/logout.html`<br>`http://<host>:<port>/jasperserver[-pro]/rest_v2/serverInfo`</td>
</tr>
<tr>
<td markdown="span">Repository</td>
<td markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/resources`<br>`http://<host>:<port>/jasperserver-pro/rest_v2/domains/.../metadata` \*<br>`http://<host>:<port>/jasperserver[-pro]/rest_v2/permissions`<br>`http://<host>:<port>/jasperserver[-pro]/rest_v2/export`<br>`http://<host>:<port>/jasperserver[-pro]/rest_v2/import`<br>`http://<host>:<port>/jasperserver[-pro]/rest_v2/keys`</td>
</tr>
<tr>
<td markdown="span">Reports</td>
<td markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/reports`<br>`http://<host>:<port>/jasperserver[-pro]/rest_v2/reportExecutions`<br>`http://<host>:<port>/jasperserver[-pro]/rest_v2/reports/.../inputControls`<br>`http://<host>:<port>/jasperserver[-pro]/rest_v2/reports/.../options`<br>`http://<host>:<port>/jasperserver[-pro]/rest_v2/jobs`<br>`http://<host>:<port>/jasperserver[-pro]/rest_v2/alerts`<br>`http://<host>:<port>/jasperserver[-pro]/rest_v2/alerts/{alertId}`<br>`http://<host>:<port>/jasperserver[-pro]/rest_v2/alerts?id={ID_1}&id={ID_2}&...&id={ID_n)`<br>`http://<host>:<port>/jasperserver[-pro]/rest_v2/alerts/pause/`<br>`http://<host>:<port>/jasperserver[-pro]/rest_v2/alerts/resume/`<br>`http://<host>:<port>/jasperserver[-pro]/rest_v2/alerts/restart/`<br>`http://<host>:<port>/jasperserver[-pro]/rest_v2/alerts/calendars`<br>`http://<host>:<port>/jasperserver-pro/rest_v2/queryExecutor` \*<br>`http://<host>:<port>/jasperserver-pro/rest_v2/caches/vds` \*</td>
</tr>
<tr>
<td markdown="span">Administration<br>without<br>organizations</td>
<td markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest_v2/users`<br>`http://<host>:<port>/jasperserver[-pro]/rest_v2/users/.../attributes`<br>`http://<host>:<port>/jasperserver[-pro]/rest_v2/roles`<br>`http://<host>:<port>/jasperserver[-pro]/rest_v2/attributes`</td>
</tr>
<tr>
<td markdown="span">Administration<br>with<br>organizations \*</td>
<td markdown="span">`http://<host>:<port>/jasperserver-pro/rest_v2/organizations`<br>`http://<host>:<port>/jasperserver-pro/rest_v2/organizations/.../attributes`<br>`http://<host>:<port>/jasperserver-pro/rest_v2/organizations/.../users`<br>`http://<host>:<port>/jasperserver-pro/rest_v2/organizations/.../users/.../attributes`<br>`http://<host>:<port>/jasperserver-pro/rest_v2/organizations/.../roles`<br>`http://<host>:<port>/jasperserver-pro/rest_v2/attributes`</td>
</tr>
<tr>
<td colspan="2" markdown="span">\* Available only in commercial editions of JasperReports Server.</td>
</tr>
</table>

For progammers creating a client application, the reference chapters in this guide give the full description of the methods supported by each REST service, the path or resource expected for each method, and the parameters that are required or optional in the URL. The description of each method includes an example of the descriptors it uses and a sample of the return value.

For tools that can parse the Web Application Description Language (WADL), the following URL gives a machine-readable XML description of all supported REST v2 services:

`http://<host>:<port>/jasperserver[-pro]/rest_v2/application.wadl`

## <a id="Sending_REST_Requests_from_a_Browser"></a>Sending REST Requests from a Browser

Normally, you program your client application to send REST requests to your instance of JasperReports Server. You may also want to test certain requests or examine the response from the server, and some browsers have plug-ins to send a REST request and view the response.

However, the server includes cross-session request forgery (CSRF) protection that does not allow requests, including REST, from a browser in a different domain. Sending POST, PUT, or DELETE requests from a browser will often fail for this reason. REST requests from REST-client applications are secure and are not stopped by CSRF protection.

To allow testing of the REST API through a browser, configure your browser REST client to include the following header in every request:

`X-REMOTE-DOMAIN: 1`

## <a id="HTTP_Response_Codes"></a>HTTP Response Codes

JasperReports Server REST services return standard HTTP status codes. In case of an error, a detailed message may be present in the body as plain text. Client error codes are of type 4xx, while server errors are of type 5xx. The following table lists all the standard HTTP codes. Each service returns typical success and error messages that are given in the reference chapter for that service.

**HTTP Response Codes**

<table markdown="1">
<tr>
<td colspan="2" markdown="span">Success Messages</td>
<td colspan="2" markdown="span">Client Error</td>
<td colspan="2" markdown="span">Server Errors</td>
</tr>
<tr>
<td markdown="span">Code</td>
<td markdown="span">Message</td>
<td markdown="span">Code</td>
<td markdown="span">Message</td>
<td markdown="span">Code</td>
<td markdown="span">Message</td>
</tr>
<tr>
<td markdown="span">100</td>
<td markdown="span">Continue</td>
<td markdown="span">400</td>
<td markdown="span">Bad Request</td>
<td markdown="span">500</td>
<td markdown="span">Internal Server Error</td>
</tr>
<tr>
<td markdown="span">101</td>
<td markdown="span">Switching Protocols</td>
<td markdown="span">401</td>
<td markdown="span">Unauthorized</td>
<td markdown="span">501</td>
<td markdown="span">Not Implemented</td>
</tr>
<tr>
<td markdown="span">200</td>
<td markdown="span">OK</td>
<td markdown="span">402</td>
<td markdown="span">Payment Required</td>
<td markdown="span">502</td>
<td markdown="span">Bad Gateway</td>
</tr>
<tr>
<td markdown="span">201</td>
<td markdown="span">Created</td>
<td markdown="span">403</td>
<td markdown="span">Forbidden</td>
<td markdown="span">503</td>
<td markdown="span">Service Unavailable</td>
</tr>
<tr>
<td markdown="span">202</td>
<td markdown="span">Accepted</td>
<td markdown="span">404</td>
<td markdown="span">Not Found</td>
<td markdown="span">504</td>
<td markdown="span">Gateway Time-out</td>
</tr>
<tr>
<td markdown="span">203</td>
<td markdown="span">Non-Authoritative Information</td>
<td markdown="span">405</td>
<td markdown="span">Method Not Allowed</td>
<td markdown="span">505</td>
<td markdown="span">HTTP Version Not Supported</td>
</tr>
<tr>
<td markdown="span">204</td>
<td markdown="span">No Content</td>
<td markdown="span">406</td>
<td markdown="span">Not Acceptable</td>
<td rowspan="12" colspan="2" markdown="span"> </td>
</tr>
<tr>
<td markdown="span">205</td>
<td markdown="span">Reset Content</td>
<td markdown="span">407</td>
<td markdown="span">Proxy Authentication Required</td>
</tr>
<tr>
<td markdown="span">206</td>
<td markdown="span">Partial Content</td>
<td markdown="span">408</td>
<td markdown="span">Request Time-out</td>
</tr>
<tr>
<td markdown="span">300</td>
<td markdown="span">Multiple Choices</td>
<td markdown="span">409</td>
<td markdown="span">Conflict</td>
</tr>
<tr>
<td markdown="span">301</td>
<td markdown="span">Moved Permanently</td>
<td markdown="span">410</td>
<td markdown="span">Gone</td>
</tr>
<tr>
<td markdown="span">302</td>
<td markdown="span">Found</td>
<td markdown="span">411</td>
<td markdown="span">Length Required</td>
</tr>
<tr>
<td markdown="span">303</td>
<td markdown="span">See Other</td>
<td markdown="span">412</td>
<td markdown="span">Precondition Failed</td>
</tr>
<tr>
<td markdown="span">304</td>
<td markdown="span">Not Modified</td>
<td markdown="span">413</td>
<td markdown="span">Request Entity Too Large</td>
</tr>
<tr>
<td markdown="span">305</td>
<td markdown="span">Use Proxy</td>
<td markdown="span">414</td>
<td markdown="span">Request URI Too Large</td>
</tr>
<tr>
<td markdown="span">307</td>
<td markdown="span">Temporary Redirect</td>
<td markdown="span">415</td>
<td markdown="span">Unsupported Media Type</td>
</tr>
<tr>
<td rowspan="2" colspan="2" markdown="span"> </td>
<td markdown="span">416</td>
<td markdown="span">Requested Range Not Satisfiable</td>
</tr>
<tr>
<td markdown="span">417</td>
<td markdown="span">Expectation Failed</td>
</tr>
</table>

## <a id="Deprecated_Web_Services"></a>Deprecated Web Services

The server's first REST API (now called v1) is deprecated. These services are no longer supported, do not work with the latest features of the server, and are never guaranteed to succeed. Note that meanings of PUT and POST were reversed in the REST v1 API.

**Deprecated REST v1 Services**

<table markdown="1">
<tr>
<td markdown="span">Web Service</td>
<td markdown="span">URLs</td>
</tr>
<tr>
<td markdown="span">Login</td>
<td markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest/login`<br>`http://<host>:<port>/jasperserver[-pro]/j_spring_security_check`<br>`http://<host>:<port>/jasperserver[-pro]/GetEncryptionKey`</td>
</tr>
<tr>
<td markdown="span">Repository</td>
<td markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest/resources`<br>`http://<host>:<port>/jasperserver[-pro]/rest/resource`<br>`http://<host>:<port>/jasperserver[-pro]/rest/permission`</td>
</tr>
<tr>
<td markdown="span">Reports</td>
<td markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest/report`<br>`http://<host>:<port>/jasperserver[-pro]/rest/jobsummary`<br>`http://<host>:<port>/jasperserver[-pro]/rest/job`</td>
</tr>
<tr>
<td markdown="span">Administration<br>without<br>organizations</td>
<td markdown="span">`http://<host>:<port>/jasperserver[-pro]/rest/user`<br>`http://<host>:<port>/jasperserver[-pro]/rest/attribute`<br>`http://<host>:<port>/jasperserver[-pro]/rest/role`</td>
</tr>
<tr>
<td markdown="span">Administration<br>with<br>organizations \*</td>
<td markdown="span">`http://<host>:<port>/jasperserver-pro/rest/organization`<br>`http://<host>:<port>/jasperserver-pro/rest/user`<br>`http://<host>:<port>/jasperserver-pro/rest/attribute`<br>`http://<host>:<port>/jasperserver-pro/rest/role`</td>
</tr>
<tr>
<td colspan="2" markdown="span">\* Available only in commercial editions of JasperReports Server.</td>
</tr>
</table>

The original SOAP web services at the following URLs are also deprecated and no longer supported. The SOAP web services will no longer be maintained or updated to work with new features of the server. In particular, the SOAP web services do not support interactive charts or interactive HTML5 tables. Though the server may still respond to these methods, they are never guaranteed to work.

The SOAP web services often refer to the `http://www.jasperforge.org/jasperserver/ws` namespace. This namespace is only an identifier; it is not intended to be a valid URL.

**Deprecated SOAP Web Services**

<table markdown="1">
<tr>
<td markdown="span">Edition</td>
<td markdown="span">Web Service</td>
<td markdown="span">URL</td>
</tr>
<tr>
<td rowspan="3" markdown="span">Community Project</td>
<td markdown="span">Repository</td>
<td markdown="span">`http://<host>:<port>/jasperserver/services/repository`</td>
</tr>
<tr>
<td markdown="span">Scheduling</td>
<td markdown="span">`http://<host>:<port>/jasperserver/services/ReportScheduler`</td>
</tr>
<tr>
<td markdown="span">Administration</td>
<td markdown="span">`http://<host>:<port>/jasperserver/services/UserAndRoleManagementService`</td>
</tr>
<tr>
<td rowspan="4" markdown="span">Commercial Editions</td>
<td markdown="span">Repository</td>
<td markdown="span">`http://<host>:<port>/jasperserver-pro/services/repository`</td>
</tr>
<tr>
<td markdown="span">Scheduling</td>
<td markdown="span">`http://<host>:<port>/jasperserver-pro/services/ReportScheduler`</td>
</tr>
<tr>
<td markdown="span">Domains</td>
<td markdown="span">`http://<host>:<port>/jasperserver-pro/services/DomainServices`</td>
</tr>
<tr>
<td markdown="span">Administration</td>
<td markdown="span">`http://<host>:<port>/jasperserver-pro/services/UserAndRoleManagementService`</td>
</tr>
</table>
