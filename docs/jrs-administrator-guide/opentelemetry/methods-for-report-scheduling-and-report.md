# Methods for Report Scheduling and Report Execution

In our current implementation, we have changed the Scheduler method names for scheduling and execution of the report. These method names are also known as span names of the Scheduler. By default, the method names are the combination of `<className>.<methodName>`. You can modify or rename the span name. Based on the changed name, the updated names appear in the Jaeger UI.

The below table includes the list of the changed span or method names of Scheduler. With the changed method names, you can now search traces of logs specific to report scheduling and execution in Jaeger UI.

**Scheduler Method Names for Report Scheduling and Execution**

| Original Method Names | Updated Method Names |
|---|---|
| <code>JobsJaxrsService.scheduleJobWithProcessedParameters</code> | <code>scheduleJob</code> |
| <code>JobsServiceImpl.scheduleJob</code> | <code>scheduleJobService</code> |
| <code>ReportSchedulingFacade.scheduleJob</code> | <code>scheduleJobDAO</code> |
| <code>HibernateReportJobsPersistenceService.saveJob</code> | <code>scheduleJobDAOImpl</code> |
| <code>ReportJobsQuartzScheduler.scheduleJob</code> | <code>scheduleQuartzJob</code> |
| <code>ReportExecutionJobMailNotificationImpl.sendMailNotification</code> | <code>sendMailNotification</code> |
| <code>ReportExecutionJobAlertImpl.sendAlertMail</code> | <code>sendAlertMail</code> |
| <code>InternalReportExecutor.createOutputs</code> | <code>createReportOutput</code> |
| <code>InternalReportExecutor.executeReport</code> | <code>executeReportInternal</code> |
| <code>EngineServiceImpl.java.runReport</code> | <code>runReport</code> |

The following figure shows the list of span names of Scheduler for report scheduling in Jaeger UI. You can search a span name by searching "schedule" in Operations to view span names specific to report scheduling in Jaeger UI.

![](../images/view-scheduler-filtered-traces-in-tags-f42f29.png)

*Figure 104: Scheduler Span Names for Report Scheduling*

The report execution happens when a job is scheduled for a report. The following figure shows the list of span names of Scheduler for report execution in Jaeger UI. You can search a span name by searching "execute" in Operations to view span names specific to report execution in the Jaeger UI.

![](../images/scheduler-execute-method-names-5246ee.png)

*Figure 105: Scheduler Span Names for Report Execution*
