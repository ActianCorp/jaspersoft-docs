---
title: "Working with a Collection of JavaBeans Data Adapter"
---

# Working with a Collection of JavaBeans Data Adapter

A collection of JavaBeans data adapters allows you to use JavaBeans as data for a report. In this context, a JavaBean is a Java class that exposes its attributes with a series of `get` methods, with the following syntax:

`public <`*returnType*`> getXXX()`

where `<``returnType``>` (the return value) is a generic Java class or a primitive type (such as `int`, `double`).

## Implementing the Factory Class for a Collection of JavaBeans

The collection of JavaBeans data adapter uses an external class (named `Factory`) to produce some objects (the JavaBeans) that constitute the data to pass to the report. To use a collection of JavaBeans as a data adapter in Jaspersoft Studio, you must create an instance of the `Factory` class and provide a static method to instantiate different JavaBeans and to return them as a collection (`java.util.Collection`) or an array (`Object[]`). The following example shows how to write an instance of the `Factory` class.

Suppose that you have a collection of JavaBeans, where the data is represented by a set of objects of type `PersonBean`. The following table shows the code for `PersonBean`, which contains two fields: `name` (the person’s name) and `age`:

**`PersonBean` example**

|   |
| --- |
| <code>public class PersonBean<br>&#123;<br>&nbsp;&nbsp;private String name = "";<br>&nbsp;&nbsp;private int age = 0;<br><br>&nbsp;&nbsp;public PersonBean&#40;String name, int age&#41;<br>&nbsp;&nbsp;&#123;<br>&nbsp;&nbsp;&nbsp;&nbsp;this.name = name;<br>&nbsp;&nbsp;&nbsp;&nbsp;this.age = age;<br>&nbsp;&nbsp;&#125;<br>&nbsp;&nbsp;public int getAge&#40;&#41;<br>&nbsp;&nbsp;&#123;<br>&nbsp;&nbsp;&nbsp;&nbsp;return age;<br>&nbsp;&nbsp;&#125;<br><br>&nbsp;&nbsp;public String getName&#40;&#41;<br>&nbsp;&nbsp;&#123;<br>&nbsp;&nbsp;&nbsp;&nbsp;return name;<br>&nbsp;&nbsp;&#125;<br>&#125;</code> |

To use this collection of beans, you need to create an instance of the `Factory` class. Your class, named `TestFactory`, must contain the actual data that is used by the report. In this case, it is something similar to this:

**`PersonBean` example - Class result**

|   |
| --- |
| <code>public class TestFactory<br>&#123;<br><br>&nbsp;&nbsp;public static java.util.Collection generateCollection&#40;&#41;<br>&nbsp;&nbsp;&nbsp;&nbsp;&#123;<br>&nbsp;&nbsp;&nbsp;&nbsp;java.util.Vector collection = new java.util.Vector&#40;&#41;;<br>&nbsp;&nbsp;&nbsp;&nbsp;collection.add&#40;new PersonBean&#40;"Ted", 20&#41; &#41;;<br>&nbsp;&nbsp;&nbsp;&nbsp;collection.add&#40;new PersonBean&#40;"Jack", 34&#41; &#41;;<br>&nbsp;&nbsp;&nbsp;&nbsp;collection.add&#40;new PersonBean&#40;"Bob", 56&#41; &#41;;<br>&nbsp;&nbsp;&nbsp;&nbsp;collection.add&#40;new PersonBean&#40;"Alice",12&#41; &#41;;<br>&nbsp;&nbsp;&nbsp;&nbsp;collection.add&#40;new PersonBean&#40;"Robin",22&#41; &#41;;<br>&nbsp;&nbsp;&nbsp;&nbsp;collection.add&#40;new PersonBean&#40;"Peter",28&#41; &#41;;<br><br>&nbsp;&nbsp;&nbsp;&nbsp;return collection;<br>&nbsp;&nbsp;&#125;<br>&#125;</code> |

A data adapter based on this class would represent five JavaBeans of `PersonBean` type.

## Creating a Data Adapter from a Factory Class

Once you have created your `Factory` class instance, you can create a data adapter that uses your collection of JavaBeans.

1. Create the connection globally or locally:
    - To create the connection globally, right-click **Data Adapters** in the Repository Explorer and choose **Create Data Adapter**.
    - To create the connection local to a project, click ![](../../assets/content/resources/images/jss-icon-new-data-adapter.png), enter a name and location for the data adapter in the **DataAdapter File** dialog, and then click **Next**.

The **Data Adapter Wizard** appears (see [Data Adapter Wizard](data-adapters-creating.md#jss-user_data_sources_3464778876_1026746)).

2. To create a connection to handle JavaBeans, select **Collection of JavaBeans** in the list of data adapter types.

The fields necessary to create a collection of JavaBeans appear.

<figure markdown="span">
  ![](../../assets/content/resources/images/jss-data-adapter-collection-of-javabeans.png)
  <figcaption markdown="span">*Figure 92:* Collection of JavaBeans Data Adapter</figcaption>
</figure>

3. Create a name for your adapter.
4. Enter the name of your Java class in the Factory class. For the example above, you would need to specify the class name for **TestFactory**.
5. Enter the name of the static method in your Factory class. In the example above, this is `generateCollection`.
6. By default, the field names in your JavaBeans become the field names in your data adapter. If your JavaBeans definition has field descriptions, and you want to use these as names in Jaspersoft Studio, select **Use field description**.
7. If necessary, you can add the path to your jar files.

## Registering the Fields

One peculiarity of a collection of JavaBeans data adapters is that the fields are exposed through `get` methods. This means that if the JavaBean has a `getXyz()` method, `xyz` becomes the name of a record field (the JavaBean represents the record).

In this example, the `PersonBean` object shows two fields: `name` and `age`. Register them in the fields list as a `String` and an `Integer`, respectively.

Create a new empty report and add the two fields by right-clicking the **Fields** node in the outline view and selecting **Add field**. The field names and the types of the fields are: name (`java.lang.String`) and age (`java.lang.Integer`).

Drag the fields into the **Detail** band and run the report. (Make sure that the active connection is the TestFactoryAdapter.) To refer to an attribute of an attribute, use periods as a separator. For example, to access the `street` attribute of an `Address` class contained in the `PersonBean`, the syntax would be `address.street`. The real call would be `<someBean>.getAddress().getStreet()`.

<figure markdown="span">
  ![](../../assets/content/resources/images/javabeans-layout.png)
  <figcaption markdown="span">*Figure 93:* Layout of a Report Based on JavaBeans</figcaption>
</figure>

If you selected **Use field description** when you specified the properties of your data adapter, the mapping between JavaBean attribute and field value uses the field description instead of the field name.

Jaspersoft Studio provides a visual tool to map JavaBean attributes to report fields. To use it, open the query window, go to the tab **JavaBean Data Source**, insert the full class name of the bean you want to explore, and click **Read attributes**. The tab displays the attributes of the specified bean class.

- If an attribute is also a Java object, you can double-click the object to display its other attributes.
- To map a field, select an attribute name and click the **Add Selected Field(s)** button.
