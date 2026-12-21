# Error Running Buildomatic Scripts

The buildomatic scripts depend on both Java and Apache Ant. Two common configuration errors are possible when attempting an installation using these scripts (if you're not using the included, bundled Apache Ant).

## Missing Java JDK

If you have the Java JRE (Java Runtime Environment) instead of the JDK, you won't have all the required utilities. In particular, you may see an error referring to the tools.jar, as in the following message:

| <code>&#91;exec&#93; &#91;ERROR&#93; BUILD FAILURE &#91;exec&#93; &#91;INFO&#93; ---------------------------------------------------- &#91;exec&#93; &#91;INFO&#93; Compilation failure &#91;exec&#93; Unable to locate the Javac Compiler in: &#91;exec&#93; c:&#92;Program Files&#92;Java&#92;jdkx.x.x&#95;xx&#92;jre&#92;..&#92;lib&#92;tools.jar &#91;exec&#93; Please ensure you are using JDK x.x or above and &#91;exec&#93; not a JRE (the com.sun.tools.javac.Main class is required). &#91;exec&#93; In most cases you can change the location of your Java &#91;exec&#93; installation by setting the JAVA&#95;HOME environment variable.</code> |
|---|

The solution is to download and install the Sun Java JDK, labeled as the Java SE Development Kit on the Oracle web site.

## Forgot to Copy the File ant-contrib.jar

If you're using your own version of Ant and your Ant instance doesn't have the ant-contrib.jar in the lib directory, you'll get an error similar to the following:

| <code>BUILD FAILED c:&#92;js-builds&#92;jasperserver&#92;buildomatic&#92;install.xml:6:</code> |
|---|

Ant failed to create a task or type. To correct the error, copy &lt;js-install&gt;/buildomatic/extra-jars/ant-contrib.jar to your &lt;apache-ant&gt;/lib directory.

## Failure with '$' Character in Passwords in Buildomatic Scripts

If your password in buildomatic scripts includes two of more '$' characters in a row, Ant will not accept it. This issue does not occur when dollar signs are separated by other characters. For example, `$pas$word$` or `pas$word$` will not fail.

If you have two consecutive dollar signs, you'll need to escape each with three more dollar signs. For example, if your password is `pa$$word`, enter it as `pa$$$$$$$$word` in the configuration file. Once you do this, JasperReports Server will set all data connections to `pa$$word`.

## Older Apache Ant Version

We recommend Apache Ant version 1.10. The earliest compatible version is Ant 1.9.

Older versions of Ant will cause an error similar to the following:

| <code>BUILD FAILED c:&#92;js-builds&#92;jasperserver&#92;buildomatic&#92;install.xml:37: Problem: failed to create task or type componentdef</code> |
|---|

To check your version of Ant and verify that it's at a high enough level, enter:

`ant -version`

If you have a earlier version of Ant, check to see if it's set in your class path by entering:

`echo $CLASSPATH`

To use the JasperReports Server version of Ant, update your `CLASSPATH` variable to point to the &lt;js-install&gt;/apache-ant/bin directory.
