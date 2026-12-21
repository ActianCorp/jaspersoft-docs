# Deploying with Kubernetes

After configuring and building the Docker images, the next step is to configure Kubernetes and Helm charts to deploy the worker pods.

In the git project, jaspersoft-containers/K8s/scalableQueryEngine/helm/ contains the following files and folders:

| File or Folder | Description |
|---|---|
| <code>Chart.yaml</code> | Helm chart for the scalable query engine. |
| <code>values.yaml</code> | Configuration values for the Helm chart. |
| <code>charts</code> | Folder containing dependencies. |
| <code>config/jndi.properties</code> | Configuration file for JNDI data sources. |
| <code>secret/keystore</code> | Folder where you place a copy of the JasperReports Server keystore. |

## Creating a Secret

The configuration files in this section contain passwords for your server and databases. If you store passwords in files, you should manage your permissions carefully to prevent unwanted access. An alternative is to store passwords in a secret, a separate data structure managed by Kubernetes. For details about secrets, see the [Kubernetes documentation](https://kubernetes.io/docs/concepts/configuration/secret/).

Use the following command to create a secret containing your passwords. Note that commands are often stored in a history, therefore it is best to create a script to run these commands:

| <code>kubectl create secret generic jrs-credentials --from-literal=appCredentialsSecretName=password --from-literal=foodmart.password=password --from-literal=audit.password=password</code> |
|---|

You can then reference this secret inside the configuration files, for example:

| <code>appCredentialsSecretName=jrs-credentials</code> |
|---|

## Configuring the Helm Chart

The tables in this section describe the properties you can set in the values.yaml file.

General settings:

| Property | Description |
|---|---|
| <code>replicaCount</code> | The number of workers to create, but has no effect if autoscaling is enabled below. The default is 1. |
| <code>jrsVersion</code> | The version of your JasperReports Server release, by default 8.0.0. |
| <code>image.tag</code> | Tag of the scalable query engine Docker image, by default <code>8.0.0</code>. |
| <code>image.name</code> | Name of the scalable query engine Docker image, which should be <code>scalable-query-engine</code>. |
| <code>image.pullPolicy</code> | The Docker image pull policy, by default <code>IfNotPresent</code>. |
| <code>image.PullSecrets</code> | If you have customized your Docker image to [pull from a private registry](https://kubernetes.io/docs/tasks/configure-pod-container/pull-image-private-registry/), specify the secret here, otherwise leave null. |
| <code>image.nameOverride</code> | Overrides the default image name; can be left as <code>&quot;&quot;</code>. |
| <code>image.fullnameOverride</code> | Overrides the full image name; can be left as <code>&quot;&quot;</code>. |

The data source properties have default values for the foodmart and sugarcrm sample data sources that you can use with the sample dashboards. In production, you should redefine config/jndi.properties for your own data sources as shown in Specifying a JNDI Data Source, and then set the corresponding values here.

| Property | Description |
|---|---|
| <code>foodmart.jdbcUrl</code> | The default URL of the foodmart data source. |
| <code>foodmart.username</code> | The username to access the foodmart data source, by default <code>postgres</code>. |
| <code>foodmart.password</code> | The password for the foodmart data source user. The default is <code>postgres</code>, but it must be entered in base64 encoded format. |
| <code>sugarcrm.jdbcUrlsugarcrm.usernamesugarcrm.password</code> | URL, password, and username for the sugarcrm sample data source, in the same format as foodmart. The default values are also <code>postgres</code>. |
| <code>audit.enabled</code> | Whether audit monitoring is enabled on JasperReports Server, by default false. When set to true, workers will attempt to write audit events to the database specified below. |
| <code>audit.jdbcUrl</code> | The URL of the database for writing audit events, by default this is the same as the server's repository. If you have a split installation with a separate audit database, specify its URL instead. |
| <code>audit.userName</code> | The username to access the audit database. |
| <code>audit.password</code> | The password to access the audit database, in base64 encoded format. |
| <code>appCredentialsSecretName</code> | Instead of storing passwords in this file, you can manually create a secret to store the server password. See Creating a Secret. |

The following table contains environment properties for the workers. For more information, see the Kubernetes documentation links in the descriptions. There are additional properties in the file templates/app-configmap.yml, mainly for the Spring configuration on the workers.

| Property | Description |
|---|---|
| <code>timeZone</code> | The default timezone that the workers use when processing reports, for example <code>&quot;America/Los&#95;Angeles&quot;</code>. The time zone names are those supported by <code>java.time.ZoneID</code>, which are defined in the [tz database](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones). |
| <code>securityContext.capabilities.drop</code> | Drops the Linux host capabilities; the default value is <code>ALL</code>. See the Kubernetes documentation about the [security context](https://kubernetes.io/docs/tasks/configure-pod-container/security-context/). |
| <code>securityContext.runAsNonRoot</code> | Runs the worker application as non-root user when true (the default). |
| <code>securityContext.runAsUser</code> | Specifies the userid to run the worker application; the default is 11099. |
| <code>securityContext.allowPrivilegeEscalation</code> | Whether to allow the container to have host privileges; the default is false. |
| <code>Service.type</code> | The [service type](https://kubernetes.io/docs/concepts/services-networking/service/#defining-a-service) for workers should be <code>ClusterIP</code>. |
| <code>Service.port</code> | The service port should be set to 8080. |
| <code>serviceAccount.enabled</code> | Enables the [service account](https://kubernetes.io/docs/tasks/configure-pod-container/configure-service-account/) on the workers; true by default. |
| <code>serviceAccount.annotations</code> | Annotations for the service account; empty <code>{}</code> by default. |
| <code>serviceAccount.name</code> | Name of the service account, by default <code>query-engine</code>. |
| <code>rbac.create</code> | Whether to create a role to use [role-based access control](https://kubernetes.io/docs/reference/access-authn-authz/rbac/); true by default. |
| <code>rbac.name</code> | Name of the role; the default should be <code>query-engine-role</code>. |
| <code>extraEnv.javaopts</code> | String to add JAVA_OPTS to the worker's [environment variables](https://kubernetes.io/docs/tasks/inject-data-application/define-environment-variable-container/). |
| <code>extraEnv.normal</code> | Additional key=value pairs to add to environment variables; there are none by default (null value). |
| <code>extraEnv.secrets</code> | Specify enviroment variables in [secrets](https://kubernetes.io/docs/concepts/configuration/secret/#using-secrets-as-environment-variables) or [configmaps](https://kubernetes.io/docs/tasks/configure-pod-container/configure-pod-configmap/); there are none by default (null value). |
| <code>extraVolumeMounts</code> | Adds volume mounts for [storage volumes](https://kubernetes.io/docs/concepts/storage/volumes/); empty <code>{}</code> by default. |
| <code>extraVolumes</code> | Adds storage volumes; empty <code>{}</code> by default. |

Health check properties:

| Property | Description |   |
|---|---|---|
| <code>healthcheck.enabled</code> | Enables the health check so Kubernetes can detect when workers are busy or down; the default is true. See the Kubernetes documentation on [liveness and readiness probes](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/#configure-probes). |   |
| <code>healthcheck.livenessProbe.&#42;</code> | The liveness probe checks whether the worker is blocked or has crashed. It has the following properties:<br>- `port` - Port of the worker, by default 8080.<br>- `initialDelaySeconds` - Time after startup when the probe begins checks, by default 120 (2 minutes).<br>- `failureThreshold` - How many failures before the worker is restarted (or marked unready), by default 24 times the period of the check.<br>- `periodSeconds` - How often the check is performed, by default 10 seconds.<br>- `timeoutSeconds` - How long the probe waits for a response before failing the check, by default 4 seconds. |   |
|   | **•** | <code>port</code> - Port of the worker, by default 8080. |
|   | **•** | <code>initialDelaySeconds</code> - Time after startup when the probe begins checks, by default 120 (2 minutes). |
|   | **•** | <code>failureThreshold</code> - How many failures before the worker is restarted (or marked unready), by default 24 times the period of the check. |
|   | **•** | <code>periodSeconds</code> - How often the check is performed, by default 10 seconds. |
|   | **•** | <code>timeoutSeconds</code> - How long the probe waits for a response before failing the check, by default 4 seconds. |
| <code>healthcheck.readinessProbe.&#42;</code> | The readiness probe checks when the worker is running but unable to process requests. It has the same properties and defaults as the liveness probe, except the value of <code>initialDelaySeconds</code> is 60 (one minute). |   |

CPU and memory resources:

| Property | Description |
|---|---|
| <code>resources.enabled</code> | Whether or not the [resource requests and limits](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/) are applied, by default true. |
| <code>resources.limits.cpu</code> | The most CPUs that each worker is allowed to use, by default 3. |
| <code>resources.limits.memory</code> | The most memory that each worker is allowed to use, by default, 4Gi (gibibytes). |
| <code>resources.requests.cpu</code> | The least number of CPUs that will be available to the worker, by default 2. |
| <code>resources.requests.memory</code> | The least amount of memory that will be available to the woker, by default 2 Gi (gibibytes). |
| <code>engineProperties.sharedCacheExpiration</code> | The length of time that cache contents are valid, by default 20m (minutes). Set this value depending on your dataset size, data update intervals, and repeated report viewing. Longer cache expiration speeds up report display times, but it takes up cache space and may not display instantaneous data.<br>There is also an issue with saved report options that do not apply if the report has run with previous values and is still in the cache. If you are having issues with report options not being applied in a report, lower the cache expiration, for example to 5m. The new values will apply when the report is generated after the previous report expires in the cache. |

Ingress load balancer:

| Property | Description |
|---|---|
| <code>ingress.enabled</code> | Whether the ingress load balancer is enabled, allowing the cluster to have multiple pods and implement stickyness, by default true. |
| <code>ingress.hosts.host</code> | Adds the valid DNS hostname to access the scalable query engine, by default null (no value). |
| <code>ingress.hosts.paths.path</code> | Application context path, by default <code>/query-engine</code>. |
| <code>ingress.hosts.paths.pathType</code> | The path type, by default <code>Prefix</code>. |
| <code>ingress.tls&#91;0&#93;.secretName</code> | Adds TLS secret name to allow secure traffic, by default null (no value). |

Redis properties:

| Property | Description |
|---|---|
| <code>rediscluster.enabled</code> | Enables the redis cluster for caching, by default true. |
| <code>rediscluster.externalRedisClusteraddress</code> | If you want to use an existing redis cluster, specify its address here, for example <code>redis://redis-cluster:6379</code>. By default, this is empty <code>{}</code> and the <code>redis-cluster.&#42;</code> properties are used to create the redis pods. |
| <code>rediscluster.externalRedisClusterpassword</code> | If you specify an external redis cluster, specify its password here, otherwise empty <code>{}</code> by default. |
| <code>redis-cluster.nameOverride</code> | If no external redis cluster is given, Kubernetes will create a new one and give it this name for identification, by default <code>query-engine-redis-cluster</code>. |
| <code>redis-cluster.cluster.nodes</code> | Number of nodes to create in the redis cluster, by default 6. |
| <code>redis-cluster.persistence.size</code> | Size of each redis node, by default 8Gi (gibibytes). |
| <code>global.redis.password</code> | Create a password for the redis cluster. |

Autoscaling properties:

| Property | Description |   |
|---|---|---|
| <code>autoscaling.enabled</code> | Enables the HorizontalPodAutoscaler (HPA) for the ; the default is true. The metrics should also be enabled so they are available for the autoscaler to work. |   |
| <code>autoscaling.&#42;</code> | The following properties define the behavior of the autoscaler:<br>- `minReplicas` - Minimum number of active workers, by default 2.<br>- `maxReplicas` - Maximum number or active workers, by default 10.<br>- `targetCPUUtilizationPercentage` - Minimum average CPU load of active workers to create a new worker (scale up), by default 50%.<br>- `targetMemoryUtilizationPercentage` - Minimum average memory usage on active workers to create a new worker (scale up), by default not specified `{}`.<br>- `scaleDown.stabilizationWindowSeconds` - Time to wait with no activity to remove a worker (scale down), by default 300 (5 minutes). |   |
|   | **•** | <code>minReplicas</code> - Minimum number of active workers, by default 2. |
|   | **•** | <code>maxReplicas</code> - Maximum number or active workers, by default 10. |
|   | **•** | <code>targetCPUUtilizationPercentage</code> - Minimum average CPU load of active workers to create a new worker (scale up), by default 50%. |
|   | **•** | <code>targetMemoryUtilizationPercentage</code> - Minimum average memory usage on active workers to create a new worker (scale up), by default not specified <code>{}</code>. |
|   | **•** | <code>scaleDown.stabilizationWindowSeconds</code> - Time to wait with no activity to remove a worker (scale down), by default 300 (5 minutes). |
| <code>customMetricScaling.enabled</code> | If you want to implement the custom metrics-based autoscaling, set this to true; the default is false. This enables the Prometheus-based autoscaling that uses the number of queued Ad Hoc tasks for scaling up. It can also be further customized for other metrics, although that is beyond the scope of this document. |   |
| <code>scalable-query-engine-scaling.&#42;</code> | Properies for the Prometheus-based autoscaler. The name and function of each property is the same as for <code>autoscaling.&#42;</code>, except for the following:<br>- `averageQueuedExecutions` - Minimum average queue length on active workers to create a new worker, by default 10. |   |
|   | **•** | <code>averageQueuedExecutions</code> - Minimum average queue length on active workers to create a new worker, by default 10. |

Ingress controller properties that configure the load balancing. It is also possible to configure a different load balancer such as AWS by modifying templates/internal-ingress.yaml, but the details are beyond the scope of this document:

| Property | Description |
|---|---|
| <code>ingressClass</code> | By default <code>intranet</code>. |
| <code>kubernetes-ingress. nameOverride</code> | By default <code>query-engine-ingress</code>. |
| <code>kubernetes-ingress. controller.replicaCount</code> | Number of ingress controller replicas, by defualt 1. |
| <code>kubernetes-ingress. controller.service.type</code> | By default <code>LoadBalancer</code>. |
| <code>kubernetes-ingress. controller.ingressClass</code> | By default <code>intranet</code>. |
| <code>kubernetes-ingress. controller.config. timeout-connect</code> | By default 30s (seconds). |
| <code>kubernetes-ingress. controller.config. timeout-check</code> | By default 60s (seconds). |
| <code>kubernetes-ingress. controller.config. timeout-client</code> | By default 240s (seconds). |
| <code>kubernetes-ingress. controller.config. timeout-server</code> | By default 240s (seconds). |
| <code>kubernetes-ingress.defaultBackend.replicaCount</code> | By default 1. |
| <code>server.tomcat. connectionTimeout</code> | Timeout request in milliseconds for a Tomcat request, by default 300000 (5 minutes). |

Server properties for the workers to access the JasperReports Server instance through the REST API:

| Property | Description |
|---|---|
| <code>jrs.server.scheme</code> | Protocol to access JasperReports Server, used to create the server URL, by default <code>http</code>. |
| <code>jrs.server.host</code> | String to create the hostname of your JasperReports Server instance to the workers within the cluster (behind the ingress load balancer). |
| <code>jrs.server.port</code> | Port number of your JasperReports Server instance, by default 80. |
| <code>jrs.server.path</code> | Path in the URL to access the server through the REST API, by default <code>jasperserver-pro/rest&#95;v2</code>. |
| <code>jrs.server.username</code> | Username to access the server's REST API. By default this is <code>jasperadmin</code>, but you might need to change it if you have multiple organizations. |
| <code>jrs.proxy.enabled</code> | Enables the proxy for the scalable query engine, by default true. |
| <code>jrs.proxy.scheme</code> | Protocol for access through the proxy, by default <code>http</code>. |
| <code>jrs.proxy.host</code> | String to create the hostname of the proxy to the workers within the cluster (behind the ingress load balancer). |
| <code>jrs.proxy.port</code> | Port number of the proxy, by default 80. |
| <code>jrs.proxy.path</code> | Path in the URL of the proxy, by defualt <code>rest&#95;v2</code>. |
| <code>jrs.proxy.username</code> | Username to reply to the proxy. By default this is <code>jasperadmin</code>, but you might need to change it if you have multiple organizations. |
| <code>jrs.proxy.timedOut</code> | Timeout in millisecons when replying to the proxy, by default 30000. |

JDBC driver properties for copying them to the workers:

| Property | Description |
|---|---|
| <code>drivers.enabled</code> | Whether or not Kubernetes will copy the JDBC driver JARs to the workers, by default true. |
| <code>drivers.image.tag</code> | Tag of the drivers image to copy from, by default 8.0.0. |
| <code>drivers.image.name</code> | Name of drivers image, by default null (empty value). |
| <code>drivers.image.pullPolicy</code> | Pull policy for the the drivers image, by default <code>IfNotPresent</code>. |
| <code>drivers.jdbcDriversPath</code> | Destination path where JDBC drivers are copied in the workers, by default /<code>usr/lib/drivers</code>. |

Logging-related properties; for more information, see [Logging and Debugging](logging-and-debugging.md):

| Property | Description |
|---|---|
| <code>metrics.enabled</code> | Enables the metrics for Prometheus-based autoscaling, by default false. |
| <code>kube-prometheus-stack.prometheus-node-exporter.hostRootFsMount</code> | Whether or not to mount Prometheus in the host file system, by default false. |
| <code>kube-prometheus-stack.grafana.service.type</code> | By default <code>NodePort</code>. |
| <code>logging.enabled</code> | Enables the Elasticsearch, Fluentd and Kibana (EFK) logging, by default false. |
| <code>logging.level</code> | Logging level in the workers, by default <code>INFO</code>. |
| <code>logging.pretty</code> | Logging format in the workers, by default false. |
| <code>fluentd.imageName</code> | By default <code>fluent/fluentd-kubernetes-daemonset</code>. |
| <code>fluentd.imageTag</code> | By default <code>v1.12.3-debian-elasticsearch7-1.0</code>. |
| <code>fluentd.esClusterName</code> | Elasticsearch cluter name, by default <code>elasticsearch</code>. |
| <code>fluentd.esPort</code> | Elasticsearch port number, by default 9200. |
| <code>elasticsearch.replicas</code> | Number of pods for Elasticsearch, by default 1. |
| <code>elasticsearch.volumeClaimTemplate.resources.requests.storage</code> | By default 10Gi (gibibytes). |
| <code>kibana.service.type</code> | By default <code>NodePort</code>. |

## Specifying a JNDI Data Source

In order to use a JNDI data source, you must specify its JDBC parameters in the file config/jndi.properties. Remove the sample databases, and add one or more JDNI data sources as follows:

| Property | Description |
|---|---|
| <code>jndi.dataSources&#91;i&#93;.&#42;</code> | Array of data source properties where <code>i</code> is zero-based. |
| <code>.name</code> | The name of JDBC database to use with JNDI, in the format <code>jdbc/&lt;jdbc-name&gt;</code>. .auth=The type of authentication, by default <code>Container</code>. |
| <code>.factory</code> | The Java factory class to use, by default <code>com.jaspersoft.jasperserver.tomcat.jndi.JSCommonsBasicDataSourceFactory</code>. |
| <code>.driverClassName</code> | JDBC driver class for this database. The JAR file for this driver must be copied into the Docker image. |
| <code>.url</code> | JDBC URL to acces the database, for exmple <code>jdbc:postgresql://&lt;hostname&gt;:&lt;port&gt;/&lt;dababase&gt;</code>. |
| <code>.username</code> | Database username. |
| <code>.password</code> | Database user password, or configure the password in a secret and provide its name here. |
| <code>.accessToUnderlying ConnectionAllowed</code> | By default true. |
| <code>.validationQuery</code> | Simple query to test the connection, usually <code>SELECT 1</code>. |
| <code>.testOnBorrow</code> | By default true. |
| <code>.maxActive</code> | The maximum number of connections to allocate in the connection pool, for example 100. |
| <code>.maxIdle</code> | The maximum number of connections to maintain in the pool when they are idle, for example 30. |
| <code>.maxWait</code> | When all connections are in use, the duration in milliseconds that the pool will let a request wait before returning a timeout. The default is 10000 (10 seconds). |

If you want to update the JNDI properties after having deployed the workers with Kubernetes, you will need to restart or redeploy the workers.

## Deploying to Kubernetes

Use the following procedure to deploy the cluster of workers using Kubernetes:

1. Download the Docker images and Helm charts from github.com as described in [Downloading the Software](downloading-the-software.md).
2. Configure and build the Docker images as described in [Docker Configuration](docker-configuration.md).
3. Add the helm dependencies with the following commands:

| <code>helm repo add prometheus-community https://prometheus-community.github.io/helm-charts helm repo add haproxytech https://haproxytech.github.io/helm-charts helm repo add bitnami https://charts.bitnami.com/bitnami helm repo add elastic https://helm.elastic.co</code> |
|---|

4. Update the helm dependencies when needed with the following commands:

| <code>cd &lt;js-install&gt;/jaspersoft-containers/K8s helm dependencies update scalableQueryEngine/helm</code> |
|---|

5. If you haven't done so already, configure the Helm chart in values.yaml for the deployment of Redis, Ingress, and the workers as described in Configuring the Helm Chart. You can also set individual values by adding `--set <parameter_name>=<paramter_value>` to the Helm commands below.
6. If you haven't done so already, configure your JNDI data sources as described in Specifying a JNDI Data Source.
7. Now you can deploy the workers on Kubernetes with the following command:

| <code>helm install engine scalableQueryEngine/helm</code> |
|---|

8. Get the ingress external IP address or nodeport and check the workers' status at:

    `<ingress-IP>/query-engine/actuator/health`
9. Configure your JasperReports Server instance as descirbed in [Configuring JasperReports Server](configuring-jasperreports-server.md), then restart your server.

    Once your server and query engine are running, you can test a dashboard that contains an Ad Hoc view. After it runs, you can check the logs as described in [Logging and Debugging](logging-and-debugging.md).
