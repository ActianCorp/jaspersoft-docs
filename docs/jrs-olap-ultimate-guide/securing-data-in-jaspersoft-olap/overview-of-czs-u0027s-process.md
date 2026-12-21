# Overview of CZS\u0027s Process

## Overview of CZS's Process

After defining their business case (as above), CZS took these steps to implement the Sales Numbers view:

| Step |   | Described in Section … |
|---|---|---|
| 1 | Identified the dimensions on which to base access control. CZS chose the Geographical Area and Product Department dimensions. | [Dimensions](configuring-czs-u0027s-ad-hoc-view/index.md) |
| 2 | Identified and created access roles. CZS identified two roles: one for managers and another for sales reps. Both are granted access to the Ad Hoc view. | [Determining Roles](configuring-czs-u0027s-ad-hoc-view/determining-roles.md) |
| 3 | Assigned the appropriate roles to each user based on each employee’ responsibilities. | [Selecting Users for the Roles](configuring-czs-u0027s-ad-hoc-view/selecting-users-for-the-roles.md) |
| 4 | Identified the attributes that are defined for each user. CZS identified five attributes: Country, Region, State, Cities, and ProductDepartment. | [Attributes and Variable Substitution](understanding-access-grant-definitions-a/attributes-and-variable-substitution.md) and [Assigning Attributes](configuring-czs-u0027s-ad-hoc-view/assigning-attributes.md) |
| 5 | Defined the correct values for each user’s attributes by editing user accounts. | [Defining Attributes for Users](configuring-czs-u0027s-ad-hoc-view/assigning-attributes.md) and the *JasperReports Server Administrator Guide* |
| 6 | Created an AGXML (access grant definition XML) file that defines the access granted to users with each role and attribute. | [Using Attributes in an Access Grant Definition](configuring-czs-u0027s-ad-hoc-view/assigning-attributes.md) and <br>[Reference Material](reference-material.md) |
| 7 | Created a Mondrian connection that pointed to their sales data and included the sales access grant definition. | [Creating a Mondrian Connection](configuring-czs-u0027s-ad-hoc-view/creating-a-mondrian-connection.md) |
| 8 | Created the Ad Hoc view that points to the Mondrian connection. | [Creating a Sales Numbers Ad Hoc View](configuring-czs-u0027s-ad-hoc-view/creating-a-sales-numbers-ad-hoc-view.md) |
| 9 | Tested the views of various users. | [Testing the Results](configuring-czs-u0027s-ad-hoc-view/testing-the-results.md) |
