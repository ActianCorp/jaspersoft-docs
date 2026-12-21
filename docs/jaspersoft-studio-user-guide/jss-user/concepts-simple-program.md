---
title: "A Simple Program"
---

# <a id="jss-user_basicnotions_2905227221_1018739"></a>A Simple Program

In conclusion, the following is an example of a simple program that shows how to produce a PDF file from a Jasper file using a data source named `JREmptyDataSource`, a utility data source that provides zero or more records without fields. The file `test.jasper`, referenced in the example, is the compiled version of the code in .

**JasperTest.java**

|   |
| --- |
| <code>import net.sf.jasperreports.engine.&#42;;<br>import net.sf.jasperreports.engine.export.&#42;;<br>import java.util.&#42;;<br>public class JasperTest<br>&#123;<br>	public static void main&#40;String&#91;&#93; args&#41;<br>	&#123;<br>		String fileName = "/devel/examples/test.jasper";<br>		String outFileName = "/devel/examples/test.pdf";<br>		HashMap hm = new HashMap&#40;&#41;;<br>		try<br>		&#123;<br>		JasperPrint print = JasperFillManager.fillReport&#40;<br>		fileName,<br>		hm,<br>		new JREmptyDataSource&#40;&#41;&#41;;<br>		JRExporter exporter =<br>		new net.sf.jasperreports.engine.export.JRPdfExporter&#40;&#41;;</code> |
| <code>			exporter.setParameter&#40;<br>				JRExporterParameter.OUTPUT&#95;FILE&#95;NAME,<br>				outFileName&#41;;<br>			exporter.setParameter&#40;<br>			JRExporterParameter.JASPER&#95;PRINT,print&#41;;<br>			exporter.exportReport&#40;&#41;;<br>			System.out.println&#40;"Created file&#58; " + outFileName&#41;;<br>		&#125;<br>		catch &#40;JRException e&#41;<br>		&#123;<br>			e.printStackTrace&#40;&#41;;<br>			System.exit&#40;1&#41;;<br>		&#125;<br>		catch &#40;Exception e&#41;<br>		&#123;<br>			e.printStackTrace&#40;&#41;;<br>			System.exit&#40;1&#41;;<br>		&#125;<br>	&#125;<br>&#125;</code> |
