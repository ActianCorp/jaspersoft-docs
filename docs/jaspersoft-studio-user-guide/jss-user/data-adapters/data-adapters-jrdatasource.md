---
title: "Working with the JRDataSource Interface"
---

# <a id="jss-user_data_sources_3464778876_1027091"></a>Working with the JRDataSource Interface

All data adapters implement the `JRDataSource` interface. Some data adapters, such as the JDBC data connections, do this indirectly using a connection and a query. Other data adapters, such as adapters for CSV files, XML documents, and collections of JavaBeans, do this directly. This section is useful if you want to understand more about the direct data adapters, or if you are interested in creating a custom data adapter.

## Understanding the JRDataSource Interface

Data supplied by a `JRDataSource` is ideally organized into records as in a table. Every `JRDataSource` must implement the following two methods:

- `public boolean next()`: Returns true if the cursor is positioned correctly in the subsequent record, false if no more records are available.
- `public Object getFieldValue(JRField jrField)`: Moves a virtual cursor to the next record

Every time JasperReports runs the `public boolean next()` method, all the fields declared in the report are filled and all the expressions (starting from those associated with the variables) are calculated again. Subsequently, JasperReports determines whether to print the header of a new group, to go to a new page, and so on. When the `next` returns false, the report is ended by printing all final bands (Group Footer, Column Footer, Last Page Footer, and Summary). The method can be called as many times as there are records present (or represented) from the data source instance.

The method `public Object getFieldValue(JRField jrField)` is called by JasperReports after a call to `next` results in a true value. In particular, it is run for every field declared in the report. In the call, a `JRField` object is passed as a parameter. It is used to specify the name, the description, and the type of the field from which to obtain the value (all this information, depending on the specific data source implementation, can be combined to extract the field value).

The type of the value returned by the `public Object getFieldValue(JRField jrField)` method has to be adequate for that declared in the `JRField` parameter, except when a `null` is returned. If the type of the field was declared as `java.lang.Object`, the method can return an arbitrary type. In this case, if required, a cast can be used in the expressions. A cast is a way to indicate the type on an object dynamically, the syntax of a cast is:

`(type)object`

in example:

`(com.jaspersoft.ireport.examples.beans.PersonBean)$F{my_person}`

Usually a cast is required when you need to call a method on the object that belongs to a particular class.

## Implementing a New JRDataSource

If the `JRDataSource` supplied with JasperReports does not meet your requirements, you can write a new `JRDataSource`. This is not a complex operation. In fact, all you have to do is create a class that implements the `JRDataSource` interface that exposes two simple methods: `next` and `getFieldValue`.

**The JRDataSource interface**

|   |
| --- |
| <code>package net.sf.jasperreports.engine;<br>public interface JRDataSource<br>&#123;<br>public boolean next&#40;&#41; throws JRException;<br>public Object getFieldValue&#40;JRField jrField&#41; throws JRException;<br>&#125;</code> |

The `next` method is used to set the current record into the data source. It has to return `true` if a new record to elaborate exists. Otherwise it returns `false`.

If the `next` method has been called positively, the `getFieldValue` method has to return the value of the requested field or `null`. Specifically, the requested field name is contained in the `JRField` object passed as a parameter. Also, `JRField` is an interface through which you can get information associated with a field—the name, description, and Java type that represents it.

Now try writing your personalized data source. You have to write a data source that explores the directory of a file system and returns the found objects (files or directories). The fields you create to manage your data source are the same as the file name, which should be named `FILENAME`; a flag that indicates whether the object is a file or a directory, which should be named `IS_DIRECTORY`; and the file size, if available, which should be named `SIZE`.

Your data source should have two constructors:

- The first receives the directory to scan as a parameter.
- The second has no parameters and uses the current directory to scan.

Once instantiated, the data source looks for the files and the directories present in the way you indicate and fills the array files.

The `next` method increases the index variable that you use to track the position reached in the array files, and returns true until you reach the end of the array.

**Sample personalized data source**

|   |
| --- |
| <code>import net.sf.jasperreports.engine.&#42;;<br>import java.io.&#42;;<br>public class JRFileSystemDataSource implements JRDataSource<br>&#123;<br>File&#91;&#93; files = null;<br>int index = -1;<br>public JRFileSystemDataSource&#40;String path&#41;<br>&#123;<br>File dir = new File&#40;path&#41;;<br>if &#40;dir.exists&#40;&#41; &amp;&amp; dir.isDirectory&#40;&#41;&#41;<br>&#123;<br>files = dir.listFiles&#40;&#41;;<br>&#125;<br>&#125;<br>public JRFileSystemDataSource&#40;&#41;<br>&#123;<br>this&#40;"."&#41;;</code> |
| <code>&#125;<br>public boolean next&#40;&#41; throws JRException<br>&#123;<br>index++;<br>if &#40;files &#33;= null &amp;&amp; index &lt; files.length&#41;<br>&#123;<br>return true;<br>&#125;<br>return false;<br>&#125;<br>public Object getFieldValue&#40;JRField jrField&#41; throws JRException<br>&#123;<br>File f = files&#91;index&#93;;<br>if &#40;f == null&#41; return null;<br>if &#40;jrField.getName&#40;&#41;.equals&#40;"FILENAME"&#41;&#41;<br>&#123;<br>return f.getName&#40;&#41;;<br>&#125;<br>else if &#40;jrField.getName&#40;&#41;.equals&#40;"IS&#95;DIRECTORY"&#41;&#41;<br>&#123;<br>return new Boolean&#40;f.isDirectory&#40;&#41;&#41;;<br>&#125;</code> |
| <code>else if &#40;jrField.getName&#40;&#41;.equals&#40;"SIZE"&#41;&#41;<br>&#123;<br>return new Long&#40;f.length&#40;&#41;&#41;;<br>&#125;<br>// Field not found...<br>return null;<br>&#125;<br>&#125;</code> |

The `getFieldValue` method returns the requested file information. Your implementation does not use the information regarding the return type expected by the caller of the method. It assumes the name has to be returned as a string. The flag `IS_DIRECTORY` as a Boolean object, and the file size as a `Long` object.

The next section shows how to use your personalized data source in Jaspersoft Studio and test it.

## Using a Custom JasperReports Data Source with Jaspersoft Studio

Jaspersoft Studio provides a special connection for your personalized data sources. It is useful for employing whatever `JRDataSource` you want to use through some kind of factory class that provides an instance of that `JRDataSource` implementation. The factory is just a simple Java class useful for testing your data source and filling a report in Jaspersoft Studio. The idea is the same as what you have seen for the collection of JavaBeans data adapter — you need to write a Java class that creates the data source through a static method and returns it. For example, if you want to test the `JRFileSystemDataSource` in the previous section, you need to create a simple class like that shown in this code sample:

**Class for testing a custom data source**

|   |
| --- |
| <code>import net.sf.jasperreports.engine.&#42;;<br>public class FileSystemDataSourceFactory &#123;<br>	public static JRDataSource createDatasource&#40;&#41;<br>&#123;<br>return new JRFileSystemDataSource&#40;"/"&#41;;<br>&#125;<br>&#125;</code> |

This class, and in particular the static method that is called, runs all the necessary code for instancing the data source correctly. In this case, you create a `JRFileSystemDataSource` object by specifying a way to scan the directory root (`"/"`).

Now that you have defined the way to obtain the `JRDataSource` you prepared and the data source is ready to be used, you can create the connection through which it can be used.

Create a connection as you normally would (see [Working with Database JDBC Connections](data-adapters-jdbc-connection.md#jss-user_data_sources_3464778876_1026774)), then select **Custom implementation of JRDataSource** from the list and specify a data source name like `TestFileSystemDataSource` (or whatever name you want), as shown below.

<figure markdown="span">
  ![](../../assets/content/resources/images/custom-data-adapter.png)
  <figcaption markdown="span">*Figure 108:* Configuring a Custom Data Adapter</figcaption>
</figure>

Next, specify the class and method to obtain an instance of your `JRFileSystemDataSource`, that is, `TestFileSystemDataSource` and `test`.

!!! note "Note"

    There is no automatic method to find the fields managed by a custom data source.

In this case, you know that the `JRFileSystemDataSource` provides three fields: `FILENAME` (String), `IS_DIRECTORY` (Boolean), and `SIZE` (Long). After you have created these fields, insert them in the report’s Detail band.

Divide the report into two columns and in the Column Header band, insert Filename and Size tags. Then add two images, one representing a document and the other an open folder. In the `Print when` expression setting of the Image element placed in the foreground, insert the expression `$F{IS_DIRECTORY}`, or use as your image expression a condition like the following:

`($F{IS_DIRECTORY}) ? “folder.png” : “file.png”`

In this example, the class that instantiated the `JRFileSystemDataSource` was very simple. But you can use more complex classes, such as one that obtains the data source by calling an Enterprise JavaBean or by calling a web service.
