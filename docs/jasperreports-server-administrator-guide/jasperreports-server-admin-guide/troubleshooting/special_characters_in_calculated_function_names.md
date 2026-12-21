---
title: "Ad Hoc Designer Function Names with Special Characters"
---

# <a id="top"></a>Ad Hoc Designer Function Names with Special Characters

In Ad Hoc Designer, special characters are not allowed in calculated function names. When you use special characters in calculated function names, an error is displayed. The only special characters allowed in calculated function names are space, and underscore.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Validation Rule for Special Characters</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`WEB-INF/classes/esapi/validation.properties`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td colspan="2" markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`Validator.ClientFunctionName`</td>
<td colspan="2" markdown="span">Sets the validation rule for special characters in Ad Hoc Designer.</td>
</tr>
</table>

To support REST API, the same validation rule must be duplicated in `WEB-INF/applicationContext-pro-remote-services.xml` as well.

```
<bean id="functionNameRegex" class="java.lang.String">
        <constructor-arg value="^[^\\s][a-zA-Z0-9\\s_]+$" /> <!-- pattern to allow function name -->
    </bean>
```
