# Binary Installer Freezes

If you run the JasperReports Server installer on any platform and the installation fails, the following resources can help you find the source of the error.

## Installer Log Files

If you get an error when running the JasperReports Server installer on any platform, look at the log file created by the installer. This log records the status and completion of installer operations. If a specific error occurred, you may find an explicit error message. Even without an explicit error message, the log file should help you locate the cause of the error.

You'll find the installer log for your platform in the following location:

| Windows: | <code>&lt;js-install&gt;/installation.log</code> |
|---|---|
| Linux: | <code>&lt;js-install&gt;/installation.log</code> |
| Mac | <code>&lt;js-install&gt;/installation.log</code> |

If you've tried multiple installs, make sure you view the most recent install log. Then you can submit the installation.log to [Jaspersoft Technical Support](https://www.jaspersoft.com/support) (https://www.jaspersoft.com/support) .

## Installer DebugTrace Mode

You can also run the installer a second time using the `--debugtrace` option. This creates a binary output file with precise details about the execution of the installer and any problems encountered. [Jaspersoft Technical Support](https://www.jaspersoft.com/support) (https://www.jaspersoft.com/support) can analyze this file.

To use the `--debugtrace` option, run the installer from the command line and specify an output filename. The precise command depends on your platform (Linux, Windows, or Mac OSX). For example, you can execute the installer with a command similar to the following:

`jasperreports-server-9.0.0_linux_x86_64.run --debugtrace install-trace-out.bin`

When you run the installer in `--debugtrace` mode, the installer takes extra time to write the binary output file. The final size of the output file is approximately 10 mg. Contact [Jaspersoft Technical Support](https://www.jaspersoft.com/support) (https://www.jaspersoft.com/support) to hand off the binary file for analysis.
