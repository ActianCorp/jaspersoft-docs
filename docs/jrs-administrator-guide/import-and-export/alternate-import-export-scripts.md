# Alternate Import-Export Scripts

Regardless of your installation method, JasperReports Server provides a third way to run import-export commands. Buildomatic is another command-line script that is based on the [Apache Ant](http://ant.apache.org/) tool to automate installations. It includes targets (sub-commands) to perform import and export operations with the same options as the scripts. The following examples compare the two commands:

| Shell Scripts: | <code>js-export.sh --everything --output-zip=js-catalog-exp.zip</code> |
|---|---|
| Buildomatic: | <code>js-ant export-everything -DexportFile=js-catalog-exp.zip</code> |

Both types of scripts are located in the `<js-install>/buildomatic` folder.

## Running Import from Buildomatic

The `import` target for ant has the following syntax:

| Windows: | <code>js-ant import -DimportFile=&lt;filename&gt; &#91;-DimportArgs=&quot;&lt;import-options&gt;&quot;&#93;</code> |
|---|---|
| Linux and Mac OSX: | <code>./js-ant import -DimportFile=&lt;filename&gt; &#91;-DimportArgs=&quot;&lt;import-options&gt;&quot;&#93;</code> <br> |

The imported file is handled as a ZIP archive if its name ends in .zip, otherwise it's handled as a directory. The `importArgs` argument is optional and can contain more than one import option.

!!! note
    !!! note
        When performing a large import using js-ant, the server should be stopped (or put into a mode with reduced load) to avoid issues with caches, configuration, and security.

The following examples are typical import commands on Windows:

```
js-ant import-help-pro
js-ant import -DimportFile=my-reports.zip
js-ant import -DimportFile=my-datasources -DimportArgs="--update"
```

The following examples are typical import commands on Linux:

```
./js-ant import-help-pro
./js-ant import -DimportFile=my-reports.zip
./js-ant import -DimportFile=my-datasources.zip -DimportArgs="--update"
```

## Running Export from Buildomatic

The `export` target for ant has the following syntax:

| Windows: | <code>js-ant export -DexportFile=&lt;filename&gt; -DexportArgs=&quot;&lt;export-options&gt;&quot;</code> |
|---|---|
| Linux and Mac OSX: | <code>./js-ant export -DexportFile=&lt;filename&gt; -DexportArgs=&quot;&lt;export-options&gt;&quot;</code> <br> |

The export file format is a ZIP file or a set of files under a new directory name. If you specify the .zip extension for your output filename, a ZIP archive is created automatically. Otherwise, an uncompressed directory with files and sub-directories is created.

The following examples are typical export commands on Linux and Windows:

```
js-ant export-help-pro
js-ant export -DexportFile=my-domains.zip
    -DexportArgs="--uris /organizations/organization_1/datasources"
js-ant export -DexportFile=my-reports-and-users.zip
    -DexportArgs="--uris /organizations/organization_1/reports
    --users jasperadmin|organization_1,joeuser|organization_1"
js-ant export -DexportFile=my-datasources
    -DexportArgs="--uris /organizations/organization_1/datasources --roles ROLE_USER"
js-ant export -DexportFile=js-everything.zip -DexportArgs="--everything"
```
