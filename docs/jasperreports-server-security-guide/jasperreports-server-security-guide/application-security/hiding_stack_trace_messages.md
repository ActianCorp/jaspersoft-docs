---
title: "Hiding Stack Trace Messages"
---

# <a id="top"></a>Hiding Stack Trace Messages

By default, JasperReports Server displays stack traces in certain error messages. Stack traces reveal some information about the application, and security experts recommend that an application not displays them.

The following setting determines what error messages are displayed:

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Hiding Stack Trace Messages</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`.../WEB-INF/applicationContext-security.xml`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td markdown="span">Bean</td>
<td markdown="span">Description</td>
</tr>
<tr>
<td markdown="span">`outputControlMap`</td>
<td markdown="span">`exceptionOutputManager`</td>
<td markdown="span">Set the roles in the list for each of the three levels of error details. Only users who have a given role sees that level of detail. See sample below.</td>
</tr>
<tr>
<td markdown="span">`outputControlMapForContexts`</td>
<td markdown="span">`exceptionOutput Manager`</td>
<td markdown="span">This property overrides the existing `outputControlMap`property of `exceptionOutputManager` in `/jasperserver-pro/rest_ v2/contexts` flow. See sample below.</td>
</tr>
</table>

Error messages contain three parts: an ID, the stack trace, and a message. You can control which of these error message parts are displayed to users based on roles.

For example, for regular users not to see stack traces, but to see error messages, remove `ROLE_USER` from the `ERROR_UID` list and add it into `MESSAGE` list, resulting in the following configuration:

```
<bean name="exceptionOutputManager" class="com.jaspersoft.jasperserver.api.common.error.handling.ExceptionOutputManagerImpl">
            <property name="outputControlMap">
                <map>
                    <entry key="ERROR_UID">
                        <list>
                            <!--<value>ROLE_USER</value>-->
                        </list>
                    </entry>
                    <entry key="STACKTRACE">
                        <list>
                            <value>ROLE_SUPERUSER</value>
                        </list>
                    </entry>
                    <entry key="MESSAGE">
                        <list>
							<value>ROLE_USER</value>
                            <value>ROLE_SUPERUSER</value>
                        </list>
                    </entry>
                </map>
            </property>
        </bean>
    </beans>
<beans profile="engine">
        <util:map id="outputControlMapForContexts">
            <entry key="ERROR_UID">
                <list>
                    <value>ROLE_USER</value>
                </list>
            </entry>
            <entry key="STACKTRACE">
                 <list>
                 <value>ROLE_SUPERUSER</value>
              </list>
          </entry>
          <entry key="MESSAGE">
              <list>
                  <value>ROLE_SUPERUSER</value>
                  <value>ROLE_ADMINISTRATOR</value>
              </list>
          </entry>
      </util:map>
</beans>
```

Access to the error messages shown in Domain Designer when executing SQL Queries can be configured separately from error messages that user can get in other places. As another example removing `ROLE_ADMINISTRATOR` from `MESSAGE` list and adding into `ERROR_UID` list will hide error messages returned by SQL in Domains, resulting in the following configuration:

```
<beans profile="engine">
        <util:map id="outputControlMapForContexts">
            <entry key="ERROR_UID">
                <list>
                    <value>ROLE_USER</value>
					<value>ROLE_ADMINISTRATOR</value>
                </list>
            </entry>
            <entry key="STACKTRACE">
                 <list>
                 <value>ROLE_SUPERUSER</value>
              </list>
          </entry>
          <entry key="MESSAGE">
              <list>
                  <value>ROLE_SUPERUSER</value>
                  <!--<value>ROLE_ADMINISTRATOR</value>-->
              </list>
          </entry>
      </util:map>
</beans>
```

When configuring error messages, keep in mind the following:

- We recommend the configuration shown above, so that users see a descriptive error message.
- You can turn off any or all error message parts, however, when both `STACKTRACE` and `MESSAGE` are not displayed to a user, a generic message is output instead. The generic message text is defined as follows:

<table markdown="1">
<tr>
<td colspan="3" markdown="span">Generic Error Message</td>
</tr>
<tr>
<td colspan="3" markdown="span">Configuration File</td>
</tr>
<tr>
<td colspan="3" markdown="span">`.../WEB-INF/bundles/jasperserver_messages*.properties`</td>
</tr>
<tr>
<td markdown="span">Property</td>
<td colspan="2" markdown="span">Value</td>
</tr>
<tr>
<td markdown="span">`generic.error.message`</td>
<td colspan="2" markdown="span">By default, `There was an error on the server. Try again or contact site administrators.` is displayed. If you modify this message, you must update the translation in all language files of the bundle.</td>
</tr>
</table>

- If you remove both `STACKTRACE` and `MESSAGE` for a given role, we recommend adding back `ERROR_UID` for that role. That way, the user will see the generic message and an ID that can be sent to administrators and correlated with events in the log file.

If you update any of the error message configuration or bundles, restart your application server or redeploy the JasperReports Server web app.
