# Requesting Raw Parameter Values

After returning from the drill-down report, you can restore the input control values applied to the main report. Using the following method, you can request raw parameter values.

| Method | URL |   |   |
|---|---|---|---|
| GET | http://&lt;host&gt;:&lt;port&gt;/jasperserver\[-pro\]**/rest_v2/reportExecutions**/requestID/**rawParameterValues** |   |   |
| Media-Type |   | Content |   |
| <code>application/json</code> |   | <code>{</code><br><code>&quot;someParameterName&quot;:&#91;&quot;someValue&quot;&#93;, &quot;someAnotherParameterName&quot;:&#91;&quot;anotherValue1&quot;,&quot;anotherValue2&quot;&#93; }</code> |   |
| Return Value on Success |   |   | Typical Return Values on Failure |
| 200 OK – The content contains the value as shown above. |   |   | 404 Not Found – When the request ID specified in the request does not exist. |
