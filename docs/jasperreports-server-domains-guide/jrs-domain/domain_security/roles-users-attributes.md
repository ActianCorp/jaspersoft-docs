---
title: "Roles, Users, and Attributes"
---

# Roles, Users, and Attributes

## <a id="roles"></a>Roles

Domain security can reference a user’s roles to determine the access permissions to grant. The following roles meet CZS’s needs:

- ROLE_SALES_MANAGER is assigned to sales managers.
- ROLE_SALES_REP is assigned to sales representatives.

CZS grants each role access to view the Sales Domain. For details about creating roles and assigning privileges, refer to the *JasperReports Server Administrator Guide*. The following shows CZS’s ROLE_SALES_REP:

<figure markdown="span">
  ![](../../assets/content/resources/images/js-CZS-Roles.png)
  <figcaption markdown="span">*Figure 47:* CZS Sales Representative Role</figcaption>
</figure>

## <a id="users"></a>Users

CZS created a user for each of their employees and assigned roles based on each employee’s level of responsibility:

| User | Role |
| --- | --- |
| Alexi | ROLE_SALES_MANAGER |
| Pete | ROLE_SALES_REP |
| Rita | ROLE_SALES_MANAGER |
| Yasmin | ROLE_SALES_REP |

For details about creating users, refer to the *JasperReports Server Administrator Guide*.

## <a id="profile_attributes"></a>User Attributes

A user attribute is a name-value pair defined at the user level that corresponds to some data in a Domain. CZS wants to be able to describe their users in terms of product lines that they sell and the cities where they sell them. So each user is assigned two attributes in addition to a role:

- The `Cities` profile attribute corresponds to the City field in the Geography item group in the Sales Domain.
- The `ProductDepartment` attribute corresponds to the Department field in the Product item group in the Sales Domain.

**UserAttributes of All CZS Users**

<table markdown="1">
<tr>
<td rowspan="2" markdown="span">User</td>
<td colspan="2" markdown="span">Profile Attributes</td>
</tr>
<tr>
<td markdown="span">Cities</td>
<td markdown="span">Product/Department</td>
</tr>
<tr>
<td markdown="span">Rita</td>
<td markdown="span">San Francisco, Los Angeles, Sacramento</td>
<td markdown="span">Television, Wireless Devices</td>
</tr>
<tr>
<td markdown="span">Pete</td>
<td markdown="span">San Francisco</td>
<td markdown="span">Television</td>
</tr>
<tr>
<td markdown="span">Yasmin</td>
<td markdown="span">San Francisco</td>
<td markdown="span">Wireless Devices</td>
</tr>
<tr>
<td markdown="span">Alexi</td>
<td markdown="span">Osaka, Sakai</td>
<td markdown="span">Wireless Devices</td>
</tr>
</table>

When these attributes are used in the security file in an access grant definition, each user’s attributes determine the data returned for them by the Domain. For example, Rita’s attribute value for `Cities` is `San Francisco, Los Angeles, Sacramento`. So she sees data for all those cities.

The following figure shows the configuration of Rita’s user account. Notice Rita’s attributes listed below her roles:

<figure markdown="span">
  ![](../../assets/content/resources/images/js-CZS-Users.png)
  <figcaption markdown="span">*Figure 48:* CZS User Rita’s Configuration</figcaption>
</figure>
