---
title: "Assigning Attributes"
---

# <a id="pro_security_AssigningProfileAttributes"></a>Assigning Attributes

!!! note "Note"

    Attributes can be defined for each server, organization, role, or user. See the *JasperReports Server Administrator Guide* for more information about defining the attributes.

Notice the attributes listed below the user’s roles in [Rita’s User Account](selecting_users_for_the_roles.md#pro_security_325391089_1007580). CZS implemented them to take advantage of the variable substitution feature, which simplifies the creation of the access grant definition. This section explains the concept.

CZS determined that they need to describe their users in terms of the product lines that they sell and the geographical areas where they sell. Thus, each CZS user is assigned five attributes:

- Four describe the employee’s geographical area of responsibility: country, region, state, and city. These attributes correspond to the levels of the Geographical Area dimension. The access grant definition shown in [Attributes and Variable Substitution](profile_attributes_and_variable_subs.md#pro_security_ProfileAttributesandVariableSubstitution) refers to these attributes.
- One describes the products that the employee is responsible for selling: product department. This attribute corresponds to the Product Line level of the product dimension.

Each user’s attributes determine the data returned to him by the view, based on an access grant definition that refers to these attributes by using variable substitution. For example, Rita’s attribute value for Cities is `San Francisco, Los Angeles, Sacramento` while Pete’s is `San Francisco`. Thus, Pete sees that a subset of the data Rita sees.

CZS assigned the following attributes to their users:

<table markdown="1">
<tr>
<td colspan="6" markdown="span">Attributes of CZS Users</td>
</tr>
<tr>
<td rowspan="3" markdown="span">User</td>
<td colspan="5" markdown="span">User Attributes</td>
</tr>
<tr>
<td colspan="4" markdown="span">Geographical</td>
<td rowspan="2" markdown="span">Product/Department</td>
</tr>
<tr>
<td markdown="span">Country</td>
<td markdown="span">Region</td>
<td markdown="span">State</td>
<td markdown="span">Cities</td>
</tr>
<tr>
<td markdown="span">Rita</td>
<td markdown="span">USA</td>
<td markdown="span">West</td>
<td markdown="span">CA</td>
<td markdown="span">San Francisco,<br>Los Angeles,<br>Sacramento,</td>
<td markdown="span">Television, Wireless Devices</td>
</tr>
<tr>
<td markdown="span">Pete</td>
<td markdown="span">USA</td>
<td markdown="span">West</td>
<td markdown="span">CA</td>
<td markdown="span">San Francisco</td>
<td markdown="span">Television</td>
</tr>
<tr>
<td markdown="span">Yasmin</td>
<td markdown="span">USA</td>
<td markdown="span">West</td>
<td markdown="span">CA</td>
<td markdown="span">San Francisco</td>
<td markdown="span">Wireless Devices</td>
</tr>
<tr>
<td markdown="span">Alexi</td>
<td markdown="span">Japan</td>
<td markdown="span">Kansai</td>
<td markdown="span">Osaka</td>
<td markdown="span">Osaka, Sakai</td>
<td markdown="span">Wireless Devices</td>
</tr>
</table>

At a high level, CZS took the following steps in defining and leveraging attributes:

1. Defined the required attributes for each user by editing the associated account. These attributes are referred to by variable substitution in the AGXML file.
2. Created an access grant definition (AGXML file) that refers to these attributes.
3. Used the access grant definition in a Mondrian connection.
4. Used the Mondrian connection in the Ad Hoc Editor.

For details about configuring attributes and Mondrian connections, refer to:

- [Defining Attributes for Users](#DefiningProfileAttributes)
- [Using Attributes in an Access Grant Definition](#pro_security_UsingProfileAttributesinAccessGrant)
- [Creating a Mondrian Connection](creating_a_mondrian_connection_czs.md#pro_security_325391089_1006740)
- [Creating a Sales Numbers Ad Hoc View](generating_a_sales_olap_view.md)

## Defining Attributes for Users<a id="DefiningProfileAttributes"></a>

Attributes can be created for each user, role, or organization defined in the server. At the user level, they are maintained as part of the account, which you can edit by clicking **Manage > Users**. CZS edited each of their users to include the attributes they mapped out during their planning phase. [Figure 36](#pro_security_325391089_1030229) shows Rita’s attributes in the **Manage > Users** page.

<figure markdown="span">
  ![](../../assets/content/resources/images/ja-ug-security-userRita-ProfileAttributes_602x397.png)
  <figcaption markdown="span">*Figure 36:* <a id="pro_security_325391089_1030229"></a>Editing Rita’s User Attributes</figcaption>
</figure>

For more information, refer to the *JasperReports Server Administrator Guide*.

## <a id="pro_security_UsingProfileAttributesinAccessGrant"></a>Using Attributes in an Access Grant Definition

With the attributes defined, CZS took advantage of them using variable substitution in their access grant definitions, as described in [Attributes and Variable Substitution](profile_attributes_and_variable_subs.md#pro_security_ProfileAttributesandVariableSubstitution).

CZS's access grant definition (`czs-access-grant.agxml`) is shown in [Access Grant Definition for CZS](reference_material.md#pro_security_CZS_agxml). It utilizes the attributes discussed in this section (Country, Region, State, Cities, and ProductDepartment).
