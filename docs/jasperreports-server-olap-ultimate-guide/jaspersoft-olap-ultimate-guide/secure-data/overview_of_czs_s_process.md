---
title: "Overview of CZS's Process"
---

# <a id="pro_security_325391089_1026696"></a>Overview of CZS's Process

After defining their business case (as above), CZS took these steps to implement the Sales Numbers view:

<table markdown="1">
<tr>
<td colspan="2" markdown="span">Step</td>
<td markdown="span">Described in Section …</td>
</tr>
<tr>
<td markdown="span">1</td>
<td markdown="span">Identified the dimensions on which to base access control. CZS chose the Geographical Area and Product Department dimensions.</td>
<td markdown="span">[Dimensions](configuring_czs_s_olap_view.md#pro_security_325391089_1006245)</td>
</tr>
<tr>
<td markdown="span">2</td>
<td markdown="span">Identified and created access roles. CZS identified two roles: one for managers and another for sales reps. Both are granted access to the Ad Hoc view.</td>
<td markdown="span">[Determining Roles](determining_roles.md#pro_security_325391089_1006284)</td>
</tr>
<tr>
<td markdown="span">3</td>
<td markdown="span">Assigned the appropriate roles to each user based on each employee’ responsibilities.</td>
<td markdown="span">[Selecting Users for the Roles](selecting_users_for_the_roles.md#pro_security_325391089_1006300)</td>
</tr>
<tr>
<td markdown="span">4</td>
<td markdown="span">Identified the attributes that are defined for each user. CZS identified five attributes: Country, Region, State, Cities, and ProductDepartment.</td>
<td markdown="span">[Attributes and Variable Substitution](profile_attributes_and_variable_subs.md#pro_security_ProfileAttributesandVariableSubstitution) and [Assigning Attributes](assigning_profile_attributes.md#pro_security_AssigningProfileAttributes)</td>
</tr>
<tr>
<td markdown="span">5</td>
<td markdown="span">Defined the correct values for each user’s attributes by editing user accounts.</td>
<td markdown="span">[Defining Attributes for Users](assigning_profile_attributes.md#DefiningProfileAttributes) and the *JasperReports Server Administrator Guide*</td>
</tr>
<tr>
<td markdown="span">6</td>
<td markdown="span">Created an AGXML (access grant definition XML) file that defines the access granted to users with each role and attribute.</td>
<td markdown="span">[Using Attributes in an Access Grant Definition](assigning_profile_attributes.md#pro_security_UsingProfileAttributesinAccessGrant) and <br>[Reference Material](reference_material.md#pro_security_325391089_1016877)</td>
</tr>
<tr>
<td markdown="span">7</td>
<td markdown="span">Created a Mondrian connection that pointed to their sales data and included the sales access grant definition.</td>
<td markdown="span">[Creating a Mondrian Connection](creating_a_mondrian_connection_czs.md#pro_security_325391089_1006740)</td>
</tr>
<tr>
<td markdown="span">8</td>
<td markdown="span">Created the Ad Hoc view that points to the Mondrian connection.</td>
<td markdown="span">[Creating a Sales Numbers Ad Hoc View](generating_a_sales_olap_view.md#pro_security_325391089_1006745)</td>
</tr>
<tr>
<td markdown="span">9</td>
<td markdown="span">Tested the views of various users.</td>
<td markdown="span">[Testing the Results](testing_the_results.md#pro_security_325391089_1013222)</td>
</tr>
</table>
