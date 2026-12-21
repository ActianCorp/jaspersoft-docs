# The users Service

The `rest_v2/users` service provides methods that allow you to list, view, create, modify, and delete user accounts, including setting role membership. The service provides improved search functionality, such as organization-based searches in commercial editions licensed to use organizations. Every method has two URL forms, one with an organization ID and one without.

Only administrative users may access the users service. System admins (`superuser`) can define and modify users anywhere in the server, and organization admins (`jasperadmin`) can define and modify users within their own organization or any sub-organizations.

Because the user ID and organization ID are used in the URL, this service can operate only on users and organizations whose ID is less than 100 characters long and does not contain spaces or special symbols. As with resource IDs, the user ID is permanent and cannot be modified for the life of the user account.

This chapter includes the following sections:

- Searching for Users
- Viewing a User
- Creating a User
- Modifying User Properties
- Deleting a User

## Searching for Users

The GET method without any user ID searches for and lists user accounts. It has options to search for users by name or by role. If no search is specified, it returns all users. The method has two forms:

- In the community edition of the server, or commercial editions without organizations, use the first form of the URL without an organization ID.
- In commercial editions with organizations, use the first URL to list all users starting from the logged-in user’s organization (root for the system admin), and use the second URL to list all users in a specified organization.

| Method | URL |   |   |
|---|---|---|---|
| GET | <code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/users?&lt;arguments&gt;</code><br><code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/organizations/orgID/users?&lt;arguments&gt;</code> |   |   |
| Argument | Type | Description |   |
| <code>search</code> | Optional<br>String | Specify a string or substring to match the user ID or full name of any user. The search is not case sensitive. |   |
| <code>requiredRole</code> | Optional<br>String | Specify a role name to list only users with this role. Repeat this argument to filter with multiple roles. In commercial editions with multiple organizations, specify roles as <code>&lt;roleName&gt;%7C&lt;orgID&gt;</code> (<code>%7C</code> is the \| character). |   |
| <code>hasAllRequiredRoles</code> | Optional<br>Boolean | When set to false with multiple <code>requiredRole</code> arguments, users will match if they have any of the given roles (OR operation). When true or not specified, users must match all of the given roles (AND operation). |   |
| <code>includeSubOrgs</code> | Optional<br>Boolean | Limits the scope of the search or list in commercial editions with multiple organizations. When set to false, the first URL form is limited to the logged-in user’s organization, and the second URL form is limited to the organization specified in the URL. When true or not specified, the scope includes the hierarchy of all child organizations. |   |
| Options |   |   |   |
| <code>accept: application/xml</code> (default)<br><code>accept: application/json</code> |   |   |   |
| Return Value on Success |   |   | Typical Return Values on Failure |
| 200 OK – The content is a set of descriptors for all users in the result.<br>204 No Content – The search did not return any users. |   |   | 404 Not Found – When the organization ID does not match any organization. The content includes an error message. |

The following example shows the first form of the URL on a community edition server:

`GET http://localhost:8080/jasperserver/rest_v2/users?search=j`

The response is a set of summary descriptors for all users containing the string "j":

```
<users>
  <user>
    <externallyDefined>false</externallyDefined>
    <fullName>jasperadmin User</fullName>
    <username>jasperadmin</username>
  </user>
  <user>
    <externallyDefined>false</externallyDefined>
    <fullName>Joe User</fullName>
    <username>joeuser</username>
  </user>
</users>
```

The next example shows the second form of the URL on a commercial edition server with multiple organizations:

`GET http://localhost:8080/jasperserver/rest_v2/organizations/Finance/users`

On servers with multiple organizations, the summary user descriptors include the organization (tenant) ID. As shown in the following example, the same username may exist in different organizations:

```
<users>
  <user>
    <externallyDefined>false</externallyDefined>
    <fullName>jasperadmin</fullName>
    <tenantId>Finance</tenantId>
    <username>jasperadmin</username>
  </user>
  <user>
    <externallyDefined>false</externallyDefined>
    <fullName>jasperadmin</fullName>
    <tenantId>Audit</tenantId>
    <username>jasperadmin</username>
  </user>
  <user>
    <externallyDefined>false</externallyDefined>
    <fullName>Joe User</fullName>
    <tenantId>Finance</tenantId>
    <username>joeuser</username>
  </user>
  <user>
    <externallyDefined>false</externallyDefined>
    <fullName>Joe User</fullName>
    <tenantId>Audit</tenantId>
    <username>joeuser</username>
  </user>
</users>
```

| !!! note<br>    ![](images/note-icon-ns-28x28-b566fd.png) | !!! note<br>    The `externallyDefined` property is true when the user is synchronized from a 3rd party such as an LDAP directory or single sign-on. For more information, see the *JasperReports Server External Authentication Cookbook*. |
|---|---|

## Viewing a User

The GET method with a user ID (`username`) retrieves a single descriptor containing the full list of user properties and roles.

- In the community edition of the server, or commercial editions without organizations, use the first form of the URL.
- In commercial editions with organizations, use the second URL to specify the user’s organization. When specifying the organization, use its unique ID, not its path. When logged in as the system admin (`superuser`), use the first URL to specify users of the root organization.

| Method | URL |   |   |
|---|---|---|---|
| GET | <code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/users/userID</code><br><code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/organizations/orgID/users/userID</code> |   |   |
| Options |   |   |   |
| <code>accept: application/xml</code> (default)<br><code>accept: application/json</code> |   |   |   |
| Return Value on Success |   |   | Typical Return Values on Failure |
| 200 OK – The content is the descriptor for the given user. |   |   | 404 Not Found – When the user ID or organization ID does not match any user or organization. The content includes an error message. |

The full user descriptor includes detailed information about the user account, including any roles. The following example shows the descriptor in XML format:

`GET http://localhost:8080/jasperserver/rest_v2/users/joeuser`

```
<user>
  <enabled>true</enabled>
  <externallyDefined>false</externallyDefined>
  <fullName>Joe User</fullName>
  <previousPasswordChangeTime>2013-04-19T18:53:07.602-07:00
  </previousPasswordChangeTime>
  <roles>
    <role>
      <externallyDefined>false</externallyDefined>
      <name>ROLE_USER</name>
    </role>
  </roles>
  <username>joeuser</username>
</user>
```

In servers with multiple organizations, the full descriptor includes the organization (tenant) ID. The following example shows the descriptor in JSON format:

`GET http://localhost:8080/jasperserver/rest_v2/organizations/Finance/users/joeuser`

```
{
  "fullName":"joeuser",
  "emailAddress":"",
  "externallyDefined":false,
  "enabled":true,
  "previousPasswordChangeTime":1366429181984,
  "tenantId":"Finance",
  "username":"joeuser",
  "roles":[
    {"name":"ROLE_USER","externallyDefined":false}]
}
```

## Creating a User

To create a user account, put all required information in a user descriptor, and include it in a PUT request to the users service, with the intended user ID (username) specified in the URL.

- In the community edition of the server, or commercial editions without organizations, use the first form of the URL.
- In commercial editions with organizations, use the second URL to specify the user’s organization. When specifying the organization, use its unique ID, not its path. When logged in as the system admin (`superuser`), use the first URL to create users in the root organization.

To create a user, the user ID in the URL must be unique on the server or in the organization. If the user ID already exists, that user account will be modified, as described in Modifying User Properties.

| Method | URL |   |   |
|---|---|---|---|
| PUT | <code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/users/userID</code><br><code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/organizations/orgID/users/userID</code> |   |   |
| Content-Type |   | Content |   |
| <code>application/xml</code><br><code>application/json</code> |   | A user descriptor that includes at least the <code>fullName</code> and <code>password</code> for the user. Even if the <code>username</code> and <code>tenantID</code> are specified in the descriptor, their values in the URL take precedence. See the table below for other properties in the user descriptor. |   |
| Return Value on Success |   |   | Typical Return Values on Failure |
| 201 Created – The user was successfully created using the values in the descriptor. The response contains the full descriptor of the new user. |   |   | 404 Not Found – When the organization ID cannot be resolved. |

The user descriptor includes the following properties when being sent for creating or updating a user:

| Property | Description |
|---|---|
| <code>username</code> | This can be omitted because the <code>userID</code> in the URL takes precedence. If a value is specified, it has no effect. |
| <code>tenantID</code> | This can be omitted because the <code>orgID</code> in the URL takes precedence. If a value is specified, it has no effect. |
| <code>fullName</code> | A string giving the name of the user that appears in the user interface, for example <code>Joe User</code>. This property is required when creating a user. |
| <code>password</code> | A string giving the password of the user. This property is required when creating a user. |
| <code>emailAddress</code> | The email address is optional, but when specified, the user can receive notifications such as when a scheduled report is available. |
| <code>roles</code> | The roles are optional because ROLE_USER is automatically assigned to all users and does not need to be specified. To assign further roles to the user, specify an array of roles with the <code>name</code> and <code>tenantId</code> properties. See the example below. |
| <code>enabled</code> | When false, the user cannot log in. If this property is omitted during user creation, its value is true (enabled) by default. Set this value to false if you want to create the user but not allow access to the server yet. |
| <code>previousPasswordChangeTime</code> | This property is set automatically by the server. Any value submitted in the descriptor is ignored. |
| <code>externallyDefined</code> | The <code>externallyDefined</code> property is true when the user is synchronized from a 3rd party such as an LDAP directory or single sign-on. When creating a user through the REST API, this property should be set to false. For more information, see the *JasperReports Server External Authentication Cookbook*. |

The following example shows the user descriptor in JSON format:

```
{
  "fullName":"Joe User",
  "emailAddress":"juser@example.com",
  "externallyDefined":false,
  "enabled":false,
  "password":"mySecretPassword",
  "roles":[
    {"name":"ROLE_MANAGER", "tenantId":"organization_1"}]
}
```

## Modifying User Properties

To modify the properties of a user account, put all desired information in a user descriptor, and include it in a PUT request to the users service, with the existing user ID (username) specified in the URL. See the properties of the descriptor in the table above.

- In the community edition of the server, or commercial editions without organizations, use the first form of the URL.
- In commercial editions with organizations, use the second URL to specify the user’s organization. When specifying the organization, use its unique ID, not its path. When logged in as the system admin (`superuser`), use the first URL to modify users of the root organization.

To modify a user, the user ID in the URL must already exist on the server or in the organization. If the user ID doesn’t exist, a user account will be created, as described in Creating a User.

| Method | URL |   |   |
|---|---|---|---|
| PUT | <code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/users/userID</code><br><code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/organizations/orgID/users/userID</code> |   |   |
| Content-Type |   | Content |   |
| <code>application/xml</code><br><code>application/json</code> |   | A user descriptor that includes the properties you want to change. The <code>username</code> and <code>tenantID</code> properties have no effect in the descriptor, their values in the URL always take precedence. For other properties, see the table in Creating a User. |   |
| Return Value on Success |   |   | Typical Return Values on Failure |
| 200 OK – The user properties were successfully updated. |   |   | 404 Not Found – When the organization ID cannot be resolved. |

To add a role to the user, specify the entire list of roles with the desired role added. To remove a role from a user, specify the entire list of roles with the desired role removed. The following example shows the descriptor in JSON format:

```
{
  "enabled":true,
  "password":"newPassword",
  "roles":[
    {"name":"ROLE_USER"},
    {"name":"ROLE_STOREMANAGER", "tenantId":"organization_1"}]
}
```

## Deleting a User

To delete a user, send the DELETE method and specify the user ID in the URL.

- In the community edition of the server, or commercial editions without organizations, use the first form of the URL.
- In commercial editions with organizations, use the second URL to specify the user’s organization. When specifying the organization, use its unique ID, not its path. When logged in as the system admin (`superuser`), use the first URL to delete users of the root organization.

When this method is successful, the user is permanently deleted.

| Method | URL |   |   |
|---|---|---|---|
| DELETE | <code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/users/userID</code><br><code>http://&lt;host&gt;:&lt;port&gt;/jasperserver&#91;-pro&#93;/rest&#95;v2/organizations/orgID/users/userID</code> |   |   |
| Return Value on Success |   |   | Typical Return Values on Failure |
| 204 No Content – The user was successfully deleted. |   |   | 404 Not Found – When the ID of the organization cannot be resolved. |
