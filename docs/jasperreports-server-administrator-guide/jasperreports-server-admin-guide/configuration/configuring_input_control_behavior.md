---
title: "Configuring Input Control Behavior"
---

# <a id="top"></a>Configuring Input Control Behavior

When defining text input controls, the default server behavior allows empty strings, even if you have configured a regular expression and made the input control mandatory. Use this setting to enforce the regular expression even on empty strings. This forces the user to provide a conforming value for the input control.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Input Control Behavior</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`.../WEB-INF/applicationContext-cascade.xml`</td>
</tr>
<tr>
<td markdown="span">Bean</td>
<td colspan="2" markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`applyRegexpToEmptyString`</td>
<td colspan="2" markdown="span">The default value of `false` gives the traditional behavior: even if a regular expression is defined, it is not applied to empty strings.<br>If you want to strictly enforce the regular expression, even on empty input strings, set this property to `true`.</td>
</tr>
</table>

You can also configure the default value that appears in each type of input control. This is the value that is displayed when the input control is not given any value. By default, the display value is `~NULL~`.

Edit the file `.../WEB-INF/applicationContext-cascade.xml` to change the following entries. The examples in comments show how you can use the default value to suggest a pattern for the input. To make an input control appear blank when no value is given, set `value=""` (an empty string).

```
<util:map id="globalDefaultValues" value-type="java.lang.String" key-type="java.lang.Byte">
    <!-- if DataType isn't defined-->
    <entry key="-1" value="~NULL~"></entry>
    <!--TYPE_TEXT = 1-->
    <!--<entry key="1" value="Enter value"></entry>-->
    <entry key="1" value="~NULL~"></entry>
    <!--TYPE_NUMBER = 2-->
    <!--<entry key="2" value="0"></entry>-->
    <entry key="2" value="~NULL~"></entry>
    <!--TYPE_DATE = 3-->
    <!--<entry key="3" value="2020-03-12"></entry>-->
    <entry key="3" value="~NULL~"></entry>
    <!--TYPE_DATE_TIME = 4-->
    <!--<entry key="4" value="2015-09-22T05:26:16"></entry>-->
    <entry key="4" value="~NULL~"></entry>
    <!--TYPE_TIME = 5-->
    <!--<entry key="5" value="13:37:54"></entry>-->
    <entry key="5" value="~NULL~"></entry>
</util:map>
```

Configuring Case Sensitivity

You can configure the following property to turn on/off the case sensitivity for input control behavior.

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Configuring the Case Sensitivity for Input Control Behavior</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`.../WEB-INF/js.config.properties`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td colspan="2" markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`inputControl.handler.values.caseSensitive`</td>
<td colspan="2" markdown="span">This property is used to set input control or filter values to case insensitivity for case-insensitive databases.<br>By default, the value is `inputControl.handler.values.caseSensitive=true`. You can set this property to `false` to ignore case sensitivity.<br>When set to `false`, the parameters or input controls validator becomes case insensitive.<br>For example, if `inputControl.handler.values.caseSensitive=true` providing `country="usa"` triggers a validation exception.<br>However, if `inputControl.handler.values.caseSensitive=false`<br>providing any of the following values is acceptable:<br>- `country="USA"`<br>- `country="UsA"`<br>- `country="usa"`</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`country="USA"`</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`country="UsA"`</td>
</tr>
<tr>
<td markdown="span"> </td>
<td markdown="span">**•**</td>
<td markdown="span">`country="usa"`</td>
</tr>
</table>

!!! note "Note"

    The parameter `caseSensitive` is also added to the existing JSON model for ExistingFilters (DynamicFilterObject) in Crosstab/Table Model.

Configuring Input Control Optimization for Select All

To optimize input control behavior for Ad Hoc report, Studio Report, Ad Hoc and Report dashlet, when all available values are selected using Select All button:

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Configuring the Input Control Optimization for Select All</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`applicationContext.xml`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td colspan="2" markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`inputControlOptimizationForSelectAll`</td>
<td colspan="2" markdown="span">When`inputControlOptimizationForSelectAll` flag is set to`true` and user has large number of available values in input control dialog and all values are selected using selectAll button then query will be optimized by using 1=1 clause instead of sending all values in IN clause.<br>When `inputControlOptimizationForSelectAll` is set to `false`, query is not optimized and all values are sent in IN clause.</td>
</tr>
</table>

!!! note "Note"

    This behavior is applicable exclusively to Multi-select Input Controls.  
    Reports having cascading Input control is not affected with this property, i.e. query won't be optimized for these reports.
