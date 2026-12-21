# Process Overview

The table below summarizes the steps CZS could take to create the Sales Domain and configure it to secure their data using user attributes and roles.

| Steps | Described in… |   |
|---|---|---|
| 1. Define a Domain. The CZS business case is met by a Sales Domain that includes the following fields from their JDBC data source: city, state, product department, sales amount, cost amount, and unit sales. | [Sales Domain](sales-domain.md) |   |
|   | 1. | Define a Domain. The CZS business case is met by a Sales Domain that includes the following fields from their JDBC data source: city, state, product department, sales amount, cost amount, and unit sales. |
| 2. Identify and create access roles. CZS needs two roles: one for managers, and another for sales representatives. Both are granted access to the Sales Domain. | [Roles](roles-users-and-attributes.md) |   |
|   | 2. | Identify and create access roles. CZS needs two roles: one for managers, and another for sales representatives. Both are granted access to the Sales Domain. |
| 3. Create users and assign appropriate roles to each one. | [Users](roles-users-and-attributes.md) |   |
|   | 3. | Create users and assign appropriate roles to each one. |
| 4. Identify and create attributes that determine each user’s access to data in the Domain. CZS needs two attributes: `Cities` and `ProductDepartment`. | [User Attributes](roles-users-and-attributes.md) |   |
|   | 4. | Identify and create attributes that determine each user’s access to data in the Domain. CZS needs two attributes: <code>Cities</code> and <code>ProductDepartment</code>. |
| 5. Prepare to test the security implementation by enabling logging and creating an example report. | [Setting Up Logging and Testing](setting-up-logging-and-testing.md) |   |
|   | 5. | Prepare to test the security implementation by enabling logging and creating an example report. |
| 6. Iteratively create, upload, and test an XML file that defines the access granted to users based on the attributes defined in step 4. | [Creating a Domain Security File](creating-a-domain-security-file.md) |   |
|   | 6. | Iteratively create, upload, and test an XML file that defines the access granted to users based on the attributes defined in step 4. |
| 7. Test the Domain as various users. | [Testing and Results](testing-and-results.md) |   |
|   | 7. | Test the Domain as various users. |
