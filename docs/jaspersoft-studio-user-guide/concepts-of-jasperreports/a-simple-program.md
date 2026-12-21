# A Simple Program

In conclusion, the following is an example of a simple program that shows how to produce a PDF file from a Jasper file using a data source named `JREmptyDataSource`, a utility data source that provides zero or more records without fields. The file test.jasper, referenced in the example, is the compiled version of the code in .

**JasperTest.java**

| <code>import net.sf.jasperreports.engine.&#42;; import net.sf.jasperreports.engine.export.&#42;; import java.util.&#42;; public class JasperTest { public static void main(String&#91;&#93; args) { String fileName = &quot;/devel/examples/test.jasper&quot;; String outFileName = &quot;/devel/examples/test.pdf&quot;; HashMap hm = new HashMap(); try { JasperPrint print = JasperFillManager.fillReport( fileName, hm, new JREmptyDataSource()); JRExporter exporter = new net.sf.jasperreports.engine.export.JRPdfExporter();</code> |
|---|
| <code>exporter.setParameter( JRExporterParameter.OUTPUT&#95;FILE&#95;NAME, outFileName); exporter.setParameter( JRExporterParameter.JASPER&#95;PRINT,print); exporter.exportReport(); System.out.println(&quot;Created file: &quot; + outFileName); } catch (JRException e) { e.printStackTrace(); System.exit(1); } catch (Exception e) { e.printStackTrace(); System.exit(1); } } }</code> |
