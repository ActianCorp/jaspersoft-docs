# Auditing and Monitoring Events

Whereas logs capture messages from the internal code of JasperReports Server, the auditing and monitoring systems capture user events. This gives an operational picture of how users interact with the server and what resources they use. Auditing and monitoring can help you see who is using the server, and what resources are the most in demand. This can help you locate bottlenecks and optimize your reports.

In broad terms, an audit event is any atomic operation that can be recorded by the audit system. Event properties and attributes are features of the event; they can be defined internally or in custom code. Auditing and monitoring rely on the same record of events, so the audit events are also available in monitoring data sources, Domains, and reports.

The following table lists the defined audit events and the information collected about them. For every recorded event, JasperReports Server logs the time it occurred and the user who initiated it. See the configuration file applicationContext-audit.xml for complete specification of the events.

| Event | Information Collected |   |
|---|---|---|
| Log in or log out | Time and user ID (recorded for every event) |   |
| Log in as | User logged in as |   |
| Run report or run a subreport within any other report | - Report referenced<br>- Data source referenced<br>- Report parameters and values<br>- Report queries (such as SQL, Domain, HQL, generated SQL)<br>- Execution start, end<br>- Query execution time (in milliseconds)<br>- Report rendering time (in milliseconds)<br>- Caching parameters<br>- Errors that occurred |   |
|   | **•** | Report referenced |
|   | **•** | Data source referenced |
|   | **•** | Report parameters and values |
|   | **•** | Report queries (such as SQL, Domain, HQL, generated SQL) |
|   | **•** | Execution start, end |
|   | **•** | Query execution time (in milliseconds) |
|   | **•** | Report rendering time (in milliseconds) |
|   | **•** | Caching parameters |
|   | **•** | Errors that occurred |
| Report schedule created, deleted, or updated | - Report referenced<br>- Scheduling parameters and values |   |
|   | **•** | Report referenced |
|   | **•** | Scheduling parameters and values |
| Scheduled report run | - Report output<br>- Report delivery parameters (such as email)<br>- Same parameters as when report is run |   |
|   | **•** | Report output |
|   | **•** | Report delivery parameters (such as email) |
|   | **•** | Same parameters as when report is run |
| Creating report in Ad Hoc Editor | - Field added as a column<br>- Field added as a group |   |
|   | **•** | Field added as a column |
|   | **•** | Field added as a group |
| Resource accessed for any reason (such as view, used in report, etc.) | - Resource referenced<br>- Resource type |   |
|   | **•** | Resource referenced |
|   | **•** | Resource type |
| Resource added or updated | - Resource referenced<br>- Resource type |   |
|   | **•** | Resource referenced |
|   | **•** | Resource type |
| Resource or folder deleted | Resource or folder referenced |   |
| Resource or folder moved | Resource or folder referenced<br>**Note**: When a resource or folder is moved, the logged URI is no longer valid. Also, when resources are moved, access events are updated in the queue, and the Home Page list of frequently accessed resources will be updated with new URIs after some delay. |   |
| Permissions added, updated, or deleted | - Resource or folder referenced<br>- Previous permissions (before update) |   |
|   | **•** | Resource or folder referenced |
|   | **•** | Previous permissions (before update) |
| User added, updated, or deleted, also user password change | - User ID<br>- User name<br>- Email<br>- Enabled flag<br>- External flag<br>- User attributes |   |
|   | **•** | User ID |
|   | **•** | User name |
|   | **•** | Email |
|   | **•** | Enabled flag |
|   | **•** | External flag |
|   | **•** | User attributes |
| Role added, updated, or deleted | - Role ID<br>- Role name<br>- Role organization |   |
|   | **•** | Role ID |
|   | **•** | Role name |
|   | **•** | Role organization |
| Organization added, updated, or deleted | - Organization ID<br>- Organization description |   |
|   | **•** | Organization ID |
|   | **•** | Organization description |
