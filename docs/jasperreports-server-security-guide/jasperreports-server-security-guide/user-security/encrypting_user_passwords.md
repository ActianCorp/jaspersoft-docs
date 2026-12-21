---
title: "Encrypting User Passwords"
---

# <a id="top"></a>Encrypting User Passwords

!!! warning "Warning"

    As of JasperReports Server 7.5, all encryption in the server relies on cryptographic keys stored in the server's keystore. For more information, see [Key and Keystore Management](../keymanagement/keystore_intro.md).

    The configuration files and properties described in this section are no longer used by this feature. They are documented here only for legacy purposes.

User passwords are stored along with user profiles in JasperReports Server's private database. Password encryption is enabled and passwords are stored as cipher text in the database by default. The following procedure enables system administrators to turn user password encryption on or off. They can also change the encryption algorithm and specify the salt key used to initiate the encryption algorithm.

To Configure User Password Encryption:

1. As a precaution, back up the server's private `jasperserver` database. To back up the default PostgreSQL database, go to the &lt;js-install> directory and run the following command:

    `pg_dump -U postgres jasperserver > js-backup.sql`

    To back up DB2, Oracle, Microsoft SQL Server, and MySQL databases, refer to your database product documentation.

2. Stop your application server. Leave your database running.

3. Export the entire contents of the repository, which includes user profiles and their passwords, with the following commands. Note that there are two dashes (`--`) in front of the command options:

    |   |   |
    | --- | --- |
    | Windows: | `cd <js-install>\buildomatic`<br>`js-export.bat --everything --output-dir js-backup-catalog` |
    | Linux: | `cd <js-install>/buildomaticjs-export.sh --everything --output-dir js-backup-catalog` |

    In the export operation, passwords are decrypted using the existing user password ciphers and re-encrypted with the import-export encryption key. This is a separate encryption that ensures that passwords are never in plain text, even when exported. For more information, see "Import and Export" in the JasperReports Server Administrator Guide.

4. Edit the properties in the following table to configure different ciphers. Both the server and the import-export scripts access the user profiles and must be configured identically. Make the same changes in both files:

    **User Password Encryption Configuration**

    <table markdown="1">
    <tr>
    <td colspan="3" markdown="span">DEPRECATED User Password Encryption Configuration</td>
    </tr>
    <tr>
    <td colspan="3" markdown="span">`<jasperserver-pro-war>/WEB-INF/applicationContext-security.xml` <br>`<js-install>/buildomatic/conf_source/iePro/applicationContext-security.xml` <br></td>
    </tr>
    <tr>
    <td markdown="span">Property</td>
    <td markdown="span">Bean</td>
    <td markdown="span">Description</td>
    </tr>
    <tr>
    <td markdown="span">`allowEncoding`</td>
    <td markdown="span">`passwordEncoder` <br></td>
    <td markdown="span">With the default setting of `true`, user passwords are encrypted when stored. When `false`, user passwords are stored in clear text in JasperReports Server's private database. We do not recommend changing this setting.</td>
    </tr>
    <tr>
    <td markdown="span">`keyInPlainText`</td>
    <td markdown="span">`passwordEncoder`</td>
    <td markdown="span">When `true`, the `secretKey` value is given as a plain text string. When `false`, the `secretKey` value is a numeric representation that can be parsed by Java's Integer.decode() method. By default, this setting is false, and the `secretKey` is in hexadecimal notation (0xAB).</td>
    </tr>
    <tr>
    <td markdown="span">`secretKey`</td>
    <td markdown="span">`passwordEncoder`</td>
    <td markdown="span">This value is the salt used by the encryption algorithm to make encrypted values unique. This value can be a text string or a numeric representation depending on the value of `keyInPlainText`.</td>
    </tr>
    <tr>
    <td markdown="span">`secretKeyAlgorithm`</td>
    <td markdown="span">`passwordEncoder`</td>
    <td markdown="span">The name of the algorithm used to process the key, by default `DESede`.</td>
    </tr>
    <tr>
    <td markdown="span">`cipherTransformation`</td>
    <td markdown="span">`passwordEncoder`</td>
    <td markdown="span">The name of the cipher transformation used to encrypt passwords, by default `DESede/CBC/ PKCS5Padding`.</td>
    </tr>
    </table>

    !!! warning "Warning"

        Change the `secretKey` value so it is different from the default.

    The `secretKey`, `secretKeyAlgorithm`, and `cipherTransformation` properties must be consistent. For example, the `secretKey` must be 24 bytes long in hexadecimal notation or 24 characters in plain text for the default cipher (DESede/CBC/PKCS5Padding). Different algorithms expect different key lengths. For more information, see Java's `javax.crypto` documentation.

5. Next, drop your existing `jasperserver` database, where the passwords had the old encoding, and recreate an empty `jasperserver` database. Follow the instructions for your database server:

    - [Dropping and Recreating the Database in PostgreSQL](#Dropping_the_Database_in_PostgreSQL)
    - [Dropping and Recreating the Database in MySQL](#Dropping_the_Database_in_MySQL)
    - [Dropping and Recreating the Database in Oracle](#Dropping_the_Database_in_Oracle)
    - [Dropping and Recreating in the Database in Microsoft SQL Server](#Dropping_the_Database_in_SQL_Server)

6. Import your exported repository contents with the following commands. The import operation restores the contents of JasperReports Server's private database, including user profiles. As the user profiles are imported, the passwords are encrypted using the new cipher settings.

    Note that there are two dashes (`--`) in front of the command options:

    |   |   |
    | --- | --- |
    | Windows: | `cd <js-install>\buildomatic`<br>`js-import.bat --input-dir js-backup-catalog` |
    | Linux: | `cd <js-install>/buildomatic`<br>`js-import.sh --input-dir js-backup-catalog` |

    During the import operation, passwords are decrypted with the import-export encryption key and then re-encrypted in the database with the new user password encryption settings. For more information, see *Setting the Import-Export Encryption Key* in the JasperReports Server Administrator Guide.

7. Use a database like the [SQuirreL tool](http://squirrel-sql.sourceforge.net/) to check the contents of the `JIUser` table in the `jasperserver` database and verify that the password column values are encrypted.

8. Restart your application server. Your database should already be running.

9. Log into JasperReports Server to verify that encryption is working properly during the log in process.

## <a id="Dropping_the_Database_in_PostgreSQL"></a>Dropping and Recreating the Database in PostgreSQL

1. Change the directory to `<js-install>/buildomatic/install_resources/sql/postgresql`.
2. Start psql using an administrator account such as PostgreSQL: `psql -U postgres`

1. Drop the `jasperserver` database, create a one, and load the `jasperserver` schema:

    ```
    drop database jasperserver;
    create database jasperserver encoding='utf8';
    \c jasperserver
    \i js-pro-create.ddl
    \i quartz.ddl
    ```

## <a id="Dropping_the_Database_in_MySQL"></a>Dropping and Recreating the Database in MySQL

1. Change the directory to `<js-install>/buildomatic/install_resources/sql/mysql`.
2. Log in to your MySQL client: `mysql -u root -p`
3. Drop the `jasperserver` database, create a one, and load the `jasperserver` schema:

    ```
    mysql>drop database jasperserver;
    mysql>create database jasperserver character set utf8;
    mysql>use jasperserver;
    mysql>source js-pro-create.ddl;
    mysql>source quartz.ddl;
    ```

## <a id="Dropping_the_Database_in_Oracle"></a>Dropping and Recreating the Database in Oracle

1. Change the directory to `<js-install>/buildomatic/install_resources/sql/oracle`.
2. Log in to your SQLPlus client, for example: `sqlplus sys/sys as sysdba`
3. Drop the `jasperserver` database, create a one, and load the `jasperserver` schema:

    ```
    SQL> drop user jasperserver cascade;
    SQL> create user jasperserver identified by password;
    SQL> connect jasperserver/password
    SQL> @js-pro-create.ddl
    SQL> @quartz.ddl
    ```

## <a id="Dropping_the_Database_in_SQL_Server"></a>Dropping and Recreating in the Database in Microsoft SQL Server

1. Change the directory to `<js-install>/buildomatic/install_resources/sql/sqlserver`.
2. Drop the `jasperserver` database, create a one, and load the `jasperserver` schema using the SQLCMD utility:

    ```
    cd <js-install>\buildomatic\install_resources\sql\sqlserver
    sqlcmd -S ServerName -Usa -Psa 
    1> DROP DATABASE [jasperserver]
    2> GO
    1> CREATE DATABASE [jasperserver]
    2> GO
    1> USE [jasperserver]
    2> GO
    1> :r js-pro-create.ddl
    2> GO
    1> :r quartz.ddl
    2> GO
    ```
