# Deployments

JasperReports Server is supported on the following platforms.

| Platform | Version | JasperReports Server | JasperReports IO At-Scale |
|---|---|---|---|
| Docker | • 20.10.x<br>• 23.0<br>• 24.0 | Certified | Certified |
| Kubernetes | • 1.25.x+ | Certified | Certified |

Jaspersoft products are compatible with various deployment platforms that support Docker and Kubernetes engines. For example, the compatibility has been confirmed on platforms such as AWS ECS, AWS EKS, Azure EKS, and Openshift. While these platforms have been tested and verified, Jaspersoft products can also be deployed on other platforms that work with Docker and Kubernetes engines.

Detailed information on Docker or Kubernetes deployments can be found in the Jaspersoft Docker Repository, accessible at [https://github.com/TIBCOSoftware/js-docker](https://github.com/TIBCOSoftware/js-docker).

## Supported Docker Images

| Image | JasperReports Server | JasperReports IO Pro | JasperReports IO At-Scale |
|---|---|---|---|
| adoptopenjdk/openjdk11:jre-11.0.8_10-alpine |   | Certified | Certified |
| tomcat:9.0.73-jdk11-openjdk<br>tomcat:9.0.73-jdk17-temurin | Certified |   |   |
| tomcat:9.0.73-jdk11-corretto<br>tomcat:9.0.73-jdk17-corretto | Certified |   |   |
| openjdk:11-jdk<br>eclipse-temurin:17-jdk | Certified, required for buildomatic image |   |   |
| amazoncorretto:11<br>amazoncorretto:17 | Certified, required for buildomatic image |   |   |
