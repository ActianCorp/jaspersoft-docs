# Docker Configuration

The first step of installing the Scalable Query Engine is to configure and build the Docker images of the worker pods.

In the git project, jaspersoft-containers/Docker/scalableQueryEngine/ contains the following files and folders:

| File or Folder | Description |
|---|---|
| <code>Dockerfile</code> | The main installation script for the Scalable Query Engine. |
| <code>.env</code> | Environment variables for building the Docker images, see the next section. |
| <code>Dockerfile.drivers</code> | Script that copies the supported JDBC Drivers from JasperReports Server to the Scalable Query Engine. |
| <code>docker-compose.yaml</code> | Compose file to orchestrate the Scalable Query Engine, its drivers, and the redis services. |
| <code>scripts</code> | Folder containing scripts for the Scalable Query Engine. |
| <code>resources/drivers</code> | Folder created by scripts with a copy of the JDBC drivers. |
| <code>resources/keystore</code> | Folder where you place a copy of the JasperReports Server keystore. |
| <code>resources/properties</code> | Folder containing properties files for the Scalable Query Engine. |

## Configuring the Docker Images

Before building the Docker images, edit the .env file to specify the following properties:

| Property | Description |
|---|---|
| <code>JASPERREPORTS&#95;SERVER&#95;VERSION</code> | JasperReports Server release version (must be 9.0.0 or higher). |
| <code>SCALABLE&#95;QUERY&#95;ENGINE&#95;IMAGE&#95;NAME</code> | Name for the Docker image, <code>scalable-query-engine</code> by default. |
| <code>SCALABLE&#95;QUERY&#95;ENGINE&#95;DRIVER&#95;IMAGE&#95;NAME</code> | Name for the JDBC drivers Docker image, <code>scalable-adhoc-drivers</code> by default. |
| <code>SCALABLE&#95;QUERY&#95;ENGINE&#95;DRIVER&#95;IMAGE&#95;TAG</code> | Docker tag for the Scalable Query Engine image, 9.0.0 by default. |
| <code>SCALABLE&#95;QUERY&#95;ENGINE&#95;IMAGE&#95;TAG</code> | Docker tag for the Scalable Query Engine Drivers image, 9.0.0 by default. |
| <code>JDK&#95;BASE&#95;IMAGE</code> | Docker image certified for the version of JasperReports Server being deployed, either <code>openjdk:11-jdk</code> for Debian or <code>amazoncorretto:11</code> for Amazon Linux 2. |
| <code>ks</code> | Path to the server's .jrsks keystore file, usually /etc/secrets/keystore. |
| <code>ksp</code> | Path to the server's .jrsksp keystore properties file, usually /etc/secrets/keystore. |
| <code>RELEASE&#95;DATE</code> | Release date of the JasperReports Server version, for example Month-Day, Year when using 9.0.0. |

## Building the Docker Images

The recommended way to build the Docker images for the Scalable Query Engine is to use `docker-compose` command as follows:

| <code>cd &lt;js-install&gt;/jaspersoft-containers/Docker/scalableQueryEngine docker-compose build</code> |
|---|

If there is an error such as "requested access to the resource is denied," then run the following commands:

| <code>sudo gpasswd -a $USER docker newgrp docker</code> |
|---|

Alternatively, you can also build the Docker images with the following commands:

| <code>cd &lt;js-install&gt; docker build -t scalable-query-engine:&lt;docker-tag&gt; -f jaspersoft-containers/Docker/scalableQueryEngine/Dockerfile . docker build -t scalable-query-engine-drivers:&lt;drivers-tag&gt; -f jaspersoft-containers/Docker/scalableQueryEngine/Dockerfile.drivers .</code> |
|---|

## Deploying with Docker Alone (Optional)

If you want to install the Ad Hoc worker with Docker alone, the deployment is simpler, but you do not have the advantages of a cluster managed through Kubernetes. If you want to deploy with Kubernetes and Helm charts, skip this section and go to [Deploying with Kubernetes](deploying-with-kubernetes.md).

Edit the file docker/application.properties to make any necessary configuration. In particular, any JNDI data source to be used in Ad Hoc views and reports needs to be configured in this properties file.

1. Copy your server's keystore and keystore properties files to &lt;js-install&gt;/jaspersoft-containers/Docker/scalableQueryEngine/resources/keystore. The keystore files must be same that JasperReports® Server used when creating its repository database.
2. Navigate to the &lt;js-install&gt; directory and run the following command:

| <code>docker network create jrs&#95;default docker-compose up -d scalable-query-engine</code> |
|---|

You can check that the worker is running at:

`<worker_ip>:8081/actuator/health.`

3. Configure your JasperReports Server instance as described in [Configuring JasperReports Server](configuring-jasperreports-server.md), then restart your server.

Once your server and query engine are running, you can test a dashboard that contains an Ad Hoc view. After it runs, you can check the worker logs with the following command on the server:

| <code>docker logs scalable-query-engine/8.0.0</code> |
|---|
