---
title: "Deployments"
---

# Deployments

The following platforms are supported on:

| Platform | Version | JasperReports Server | JasperReports IO At-Scale |
| --- | --- | --- | --- |
| Docker | • 20.10.x<br>• 23.0<br>• 24.0<br>• 27.x | Certified | Certified |
| Kubernetes | • 1.29+ | Certified | Certified |

Jaspersoft products are compatible with various deployment platforms that support Docker and Kubernetes engines. For example, the compatibility has been confirmed on platforms such as AWS ECS, AWS EKS, Azure EKS, and Openshift. While these platforms have been tested and verified, Jaspersoft products can also be deployed on other platforms that work with Docker and Kubernetes engines.

Detailed information on Docker or Kubernetes deployments can be found in the Jaspersoft Docker Repository, accessible at [https://github.com/TIBCOSoftware/js-docker](https://github.com/TIBCOSoftware/js-docker).

## Supported Docker Images

| Image | JasperReports Server | JasperReports IO Pro | JasperReports IO At-Scale |
| --- | --- | --- | --- |
| eclipse-temurin-17-alpine |   | Certified | Certified |
| tomcat:10.1.43-jdk17-temurin | Certified |   |   |
| tomcat:10-jdk17-corretto | Certified |   |   |
| eclipse-temurin:17-jdk-noble | Certified, required for buildomatic image |   |   |
