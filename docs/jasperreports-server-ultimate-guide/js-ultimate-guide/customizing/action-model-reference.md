---
title: "Action Model Reference"
---

# Action Model Reference

The action model is a complex mechanism for generating menus dynamically. In particular, menus in Ad Hoc must be generated programmatically based on the contents of the reports, for example the context menu on a column. The following high-level steps explain how menus are generated:

When generating menus, the Ad Hoc Editor follows these steps:

1. Whenever a page with menus is to be displayed for the first time, the server looks up the corresponding action model XML definition and uses JDOM (Java-based Document Object Model for XML) to build and cache a Document.
2. Subsequent viewings reference the cached Document.
3. After the page is modified (usually triggered by an Ajax Request) the server generates a client side action model in the form of a JSON expression. Based on the current page state, the client model is a filtered version of the full action model in which internationalized names and generated options are resolved, and so forth.
4. Every time a menu is requested on the client, the server looks up the context in the JSON model, and for each action, clones the appropriate HTML template for the menu and tweaks its attributes accordingly.

!!! note "Note"

    Some pages have mostly static menus that don’t change based on page contents. Other pages, such as the Ad Hoc Editor, have dynamic menus that are updated in this way in response to changes the user makes on a page.

The following sections document the XML elements used in the action model definition files. In particular, you can define various conditions at several levels so menus appear only to certain users or based on the current state of the page.

## Context

Each context represents a distinct menu type and refers to the part of the design page that launches that menu. Examples are `reportLevel`, `columnLevel`, `fieldLevel`. They're directly equivalent to the menu levels defined in the popup-style JSP files used in previous releases.

## Condition

A condition element invokes the specified server side test as a method on the view model. The enclosed actions are included in the client action model only if the test returns true.

If the test has a leading exclamation point (!), the condition tests for false:

- `test`: The name of the java method to be invoked on the view model.
- `testArgs`: Array of parameters to be passed to the above test, expressed as a comma-separated string.

## Actions

Each defined action produces one or more rows in the generated menu. The following tables describe the several action types.

<table markdown="1">
<tr>
<td colspan="2" markdown="span">`simpleAction`</td>
</tr>
<tr>
<td colspan="2" markdown="span">A standalone menu action that, when clicked, fires the specified JavaScript method.</td>
</tr>
<tr>
<td colspan="2" markdown="span">Attributes</td>
</tr>
<tr>
<td markdown="span">`id`</td>
<td markdown="span">The ID of the menu row DOM object.</td>
</tr>
<tr>
<td markdown="span">`disabled`</td>
<td markdown="span">If set to `true`, disable this row initially (shows a gray block instead).</td>
</tr>
<tr>
<td markdown="span">`labelKey`</td>
<td markdown="span">The text the menu should display. If it corresponds to an localization bundle key it is translated, otherwise it is displayed as is.</td>
</tr>
<tr>
<td markdown="span">`labelCondition`</td>
<td markdown="span">Sometimes the label value is contingent on the current state. The label condition references a Java method on the view model and should return a Boolean. A `labelCondition` defines two `labelOption` sub elements (see below).</td>
</tr>
<tr>
<td markdown="span">`clientTest`</td>
<td markdown="span">Only generate a row for this action if it passes the specified JavaScript method.<br>If the `clientTest` has a leading exclamation point (!), tests for false.</td>
</tr>
<tr>
<td markdown="span">`clientTestArgs`</td>
<td markdown="span">An array of parameters pass to the above test, expressed as a comma delimited string.</td>
</tr>
<tr>
<td markdown="span">`action`</td>
<td markdown="span">The JavaScript method to be fired when the action is taken.</td>
</tr>
<tr>
<td markdown="span">`actionArgs`</td>
<td markdown="span">An array of parameters to be passed to the above test, expressed as a string delimited by the @@ string constant.</td>
</tr>
<tr>
<td markdown="span">`leaveMenuOpen`</td>
<td markdown="span">If true the menu stays displayed after action.</td>
</tr>
</table>

<table markdown="1">
<tr>
<td colspan="2" markdown="span">**separator**</td>
</tr>
<tr>
<td colspan="2" markdown="span">Not strictly an action. Outputs a separator bar. The style of the bar automatically adjusts to the current nesting level.</td>
</tr>
<tr>
<td colspan="2" markdown="span">Attributes</td>
</tr>
<tr>
<td markdown="span">`attributesclientTest`</td>
<td markdown="span">Only generate a row for this action if it passes the specified JavaScript method.</td>
</tr>
<tr>
<td markdown="span">`clientTestArgs`</td>
<td markdown="span">An array of parameters to be passed to the above test, expressed as a string delimited by the @@ string constant.</td>
</tr>
<tr>
<td markdown="span">`disabled`</td>
<td markdown="span">Disable this row initially (shows a gray block instead).</td>
</tr>
</table>

<table markdown="1">
<tr>
<td colspan="2" markdown="span">**selectAction**</td>
</tr>
<tr>
<td colspan="2" markdown="span">A drop down (roll down) parent. Selectors can be nested up to three levels deep. The menu automatically renders the roll-downs in a nested fashion.</td>
</tr>
<tr>
<td colspan="2" markdown="span">Attributes</td>
</tr>
<tr>
<td markdown="span">`attributesdisabled`</td>
<td markdown="span">If set to `true`, disable this row initially (shows a gray block instead).</td>
</tr>
<tr>
<td markdown="span">`opened`</td>
<td markdown="span">If set to `true`, selector is opened initially.</td>
</tr>
<tr>
<td markdown="span">`labelKey`</td>
<td markdown="span">The text for the menu to display. If it corresponds to an localization bundle key it is translated, otherwise it is displayed as is.</td>
</tr>
<tr>
<td markdown="span">`labelCondition`</td>
<td markdown="span">Sometimes the label value is contingent on the current state. The label condition references a java method on the view model and should return a Boolean. A `labelCondition` defines two `labelOption` sub elements (see below).</td>
</tr>
<tr>
<td markdown="span">`clientTest`</td>
<td markdown="span">Only generate a row for this action if it passes the specified JavaScript method.</td>
</tr>
<tr>
<td markdown="span">`clientTestArgs`</td>
<td markdown="span">An array of parameters to be passed to the above test, expressed as a string delimited by the @@ string constant.</td>
</tr>
</table>

## Options

Some actions can have child elements, as described in the following tables.

<table markdown="1">
<tr>
<td colspan="2" markdown="span">**option**</td>
</tr>
<tr>
<td colspan="2" markdown="span">Child of `selectAction`. Defines a static menu option. Use this when you can't define options programmatically.</td>
</tr>
<tr>
<td colspan="2" markdown="span">Attributes</td>
</tr>
<tr>
<td markdown="span">`id`</td>
<td markdown="span">The ID of the menu row DOM object.</td>
</tr>
<tr>
<td markdown="span">`disabled`</td>
<td markdown="span">If set to `true`, disable this row initially (shows a gray block instead).</td>
</tr>
<tr>
<td markdown="span">`button`</td>
<td markdown="span">If set to `true` the option displayed as a button (as in formula builder).</td>
</tr>
<tr>
<td markdown="span">`labelKey`</td>
<td markdown="span">The text for the menu to display. If it corresponds to an localization bundle key it is translated, otherwise it is displayed as is.</td>
</tr>
<tr>
<td markdown="span">`labelCondition`</td>
<td markdown="span">Sometimes the label value is contingent on the current state. The label condition references a java method on the view model and should return a Boolean. A `labelCondition` defines two `labelOption` sub elements (see below).</td>
</tr>
<tr>
<td markdown="span">`clientTest`</td>
<td markdown="span">Only generate a row for this action if it passes the specified JavaScript method.</td>
</tr>
<tr>
<td markdown="span">`clientTestArgs`</td>
<td markdown="span">An array of parameters to be passed to the above test, expressed as a comma delimited string.</td>
</tr>
<tr>
<td markdown="span">`allowsInputTest`</td>
<td markdown="span">Show an input box in this option if it passes the specified JavaScript method.</td>
</tr>
<tr>
<td markdown="span">`allowsInputTestArgs`</td>
<td markdown="span">An array of parameters to be passed to the above test, expressed as a string delimited by the @@ string constant.</td>
</tr>
<tr>
<td markdown="span">`action`</td>
<td markdown="span">The JavaScript method to be fired when the action is taken.</td>
</tr>
<tr>
<td markdown="span">`actionArgs`</td>
<td markdown="span">An array of parameters to be passed to the above test, expressed as a comma delimited string.</td>
</tr>
<tr>
<td markdown="span">`isSelectedTest`</td>
<td markdown="span">Indicate a check mark next to this option if it passes the specified JavaScript method.</td>
</tr>
<tr>
<td markdown="span">`isSelectedTestArgs`</td>
<td markdown="span">An array of parameters to be passed to the above test, expressed as a string delimited by the @@ string constant.</td>
</tr>
</table>

<table markdown="1">
<tr>
<td colspan="2" markdown="span">**generatedOptions**</td>
</tr>
<tr>
<td colspan="2" markdown="span">Child of `selectAction`. Defines a set of dynamically-defined options.</td>
</tr>
<tr>
<td colspan="2" markdown="span">Reserved Variables (in addition to standard reserved variables)</td>
</tr>
<tr>
<td markdown="span">`${optionId}`</td>
<td markdown="span">Programmatically assigned ID. If function returns a Map this is the key part of each key-value pair, if it returns a Collection it is the `toString` value of each element.</td>
</tr>
<tr>
<td markdown="span">`${optionValue}`</td>
<td markdown="span">Programmatically assigned display value. If function returns a Map this is the value part of each key-value pair, if it returns a Collection it is the `toString` value of each element.</td>
</tr>
<tr>
<td markdown="span">`$R{<String>}`</td>
<td markdown="span">When used in a label expression attempts to internationalize the enclosed String and if it fails it returns the literal value.</td>
</tr>
<tr>
<td colspan="2" markdown="span">Attributes</td>
</tr>
<tr>
<td markdown="span">`id`</td>
<td markdown="span">The ID of the menu row DOM object.</td>
</tr>
<tr>
<td markdown="span">`function`</td>
<td markdown="span">The name of the java method to invoke on the view model that is used to generate the options. The function can return either a Map or a Collection. The type of object returned affects how the `${optionValue}` and `${optionId}` reserved variables are interpreted (see above).</td>
</tr>
<tr>
<td markdown="span">`functionArgs`</td>
<td markdown="span">An array of parameters to pass to the above test, expressed as a string delimited by the @@ string constant.</td>
</tr>
<tr>
<td markdown="span">`labelKey`</td>
<td markdown="span">The text for the menu to display. If it corresponds to an localization bundle key it is translated, otherwise it is displayed as is.</td>
</tr>
<tr>
<td markdown="span">`labelCondition`</td>
<td markdown="span">Sometimes the label value is contingent on the current state. The label condition references a java method on the view model and should return a Boolean. A `labelCondition` defines two `labelOption` sub elements (see below).</td>
</tr>
<tr>
<td markdown="span">`labelExpression`</td>
<td markdown="span">Allows a custom label to be defined and allows full use of all reserved variables. (for example, `labelExpression="${optionValue}") $R{ADH_252_DATA_ROWS}"`).</td>
</tr>
<tr>
<td markdown="span">`clientTest`</td>
<td markdown="span">Only generate a row for this action if it passes the specified JavaScript method.</td>
</tr>
<tr>
<td markdown="span">`clientTestArgs`</td>
<td markdown="span">An array of parameters to be passed to the above test, expressed as a string delimited by the @@ string constant. If no actionArgs are specified, the ${optionId} variable is automatically assigned as an argument.</td>
</tr>
<tr>
<td markdown="span">`allowsInputTest`</td>
<td markdown="span">Show an input box in this option if it passes the specified JavaScript method.</td>
</tr>
<tr>
<td markdown="span">`allowsInputTestArgs`</td>
<td markdown="span">An array of parameters to be passed to the above test, expressed as a string delimited by the @@ string constant. If no actionArgs are specified, the ${optionId} variable is automatically assigned as an argument.</td>
</tr>
<tr>
<td markdown="span">`action`</td>
<td markdown="span">The JavaScript method to be fired when the action is taken.</td>
</tr>
<tr>
<td markdown="span">`actionArgs`</td>
<td markdown="span">An array of parameters to be passed to the above test, expressed as a comma delimited string. If no actionArgs are specified, the ${optionId} variable is automatically be assigned as an argument.</td>
</tr>
<tr>
<td markdown="span">`leaveMenuOpen`</td>
<td markdown="span">If true the menu stays displayed after action (for all generated options).</td>
</tr>
<tr>
<td markdown="span">`isSelectedTest`</td>
<td markdown="span">Indicate a check mark next to this option if it passes the specified JavaScript method.</td>
</tr>
<tr>
<td markdown="span">`isSelectedTestArgs`</td>
<td markdown="span">An array of parameters to be passed to the above test, expressed as a string delimited by the @@ string constant. If no actionArgs are specified, the ${optionId} variable is automatically assigned as an argument.</td>
</tr>
<tr>
<td colspan="2" markdown="span">Default Settings (DOM attributes set automatically on each generated Option)</td>
</tr>
<tr>
<td markdown="span">`id`</td>
<td markdown="span">If not specified as an a attribute defaults to the ${optionId} variable.</td>
</tr>
<tr>
<td markdown="span">`clientTestArgs`</td>
<td markdown="span">If not specified as an a attribute defaults to the ${optionId} variable.</td>
</tr>
<tr>
<td markdown="span">`actionArgs`</td>
<td markdown="span">If not specified as an a attribute defaults to the ${optionId} variable.</td>
</tr>
<tr>
<td markdown="span">`isSelectedArgs`</td>
<td markdown="span">If not specified as an a attribute defaults to the ${optionId} variable.</td>
</tr>
</table>

<table markdown="1">
<tr>
<td colspan="2" markdown="span">**labelOption**</td>
</tr>
<tr>
<td colspan="2" markdown="span">Child of `labelFunction`. Every `labelFunction` element should have two `labelOption` elements as children. One of them is used to define the action label depending on the result of the `labelCondition`.</td>
</tr>
<tr>
<td colspan="2" markdown="span">Attributes</td>
</tr>
<tr>
<td markdown="span">`attributesfunctionResponse`</td>
<td markdown="span">A Boolean string. If the parent `labelCondition` result matches this Boolean value, this `labelOption` is used.</td>
</tr>
<tr>
<td markdown="span">`labelKey`</td>
<td markdown="span">The text for the menu to display. If it corresponds to an localization bundle key it is translated, otherwise it is displayed as `isgenerateFromTemplate`.</td>
</tr>
</table>

<table markdown="1">
<tr>
<td colspan="2" markdown="span">**generateFromTemplate**</td>
</tr>
<tr>
<td colspan="2" markdown="span">Programmatically generates multiple actions by specifying a function to iterate over the enclosed template. The template can be any valid action structure, it can include multiple actions and/or nested actions.</td>
</tr>
<tr>
<td colspan="2" markdown="span">Reserved Variables (in addition to standard reserved variables)</td>
</tr>
<tr>
<td markdown="span">`${templateInjectionIndex}`</td>
<td markdown="span">The zero-based index of the current iteration.</td>
</tr>
<tr>
<td markdown="span">`${templateInjectionId}`</td>
<td markdown="span">Programmatically assigned ID. If function returns a Map this is the key part of each key-value pair, if it returns a Collection it is the `toString` value of each element.</td>
</tr>
<tr>
<td markdown="span">`${templateInjectionValue}`</td>
<td markdown="span">Programmatically assigned value. If function returns a Map this is the value part of each key-value pair, if it returns a Collection it is the `toString` value of each element.</td>
</tr>
<tr>
<td colspan="2" markdown="span">Attributes</td>
</tr>
<tr>
<td markdown="span">`function`</td>
<td markdown="span">The name of the java method to be invoked on the view model that is used as the template iterator. The function can return either a Map or a Collection. The type of object returned affects how the reserved variables `${templateInjectionId}` and `${templateInjectionValue}` are interpreted (see above).</td>
</tr>
<tr>
<td markdown="span">`functionArgs`</td>
<td markdown="span">An array of parameters to be passed to the above test, expressed as a string delimited by the @@ string constant.</td>
</tr>
<tr>
<td colspan="2" markdown="span">Child Elements</td>
</tr>
<tr>
<td colspan="2" markdown="span">Any valid action structure, which is used as the template.</td>
</tr>
</table>

## Special Expressions

The following special expressions are converted to built-in variable values when used as arguments for client functions:

| Expression | Definition |
| --- | --- |
| `${selected}` | The JavaScript array of selected objects on the client. |
| `${event}` | The JavaScript event object. |
| `${label}` | The generated label for this menu. |

## Menu DHTML API

This is a set of JavaScript functions defined on actionModel.js to dynamically manipulate a menu’s look and feel after it's been displayed. You can use them to change the Ad Hoc Editor menus in run-time. Most of them take the `menuRow` or the `menuRow`’s identifier as arguments. Some have additional arguments as well. For more information about the additional arguments, refer to the code itself.

| Function | Description |
| --- | --- |
| `hideInputForOption` | Hide the input box on the option. |
| `showInputForOption` | Show the input box on the option. |
| `setRowColor` | Set the `backgroundColor` to the specified color. |
| `resetRowColor` | Restore original background color. |
| `getLabel` | Return the current label for this row. |
| `setLabel` | Set the label for this row. |
| `disableRow` | Grey out the row. |
| `enableRow` | Restore the row to active state. |
