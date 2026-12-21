# Configuring a Cluster in Kubernetes

This chapter explains how to configure and optimize a Jaspersoft IO At-Scale kubernetes cluster.

A kubernetes cluster is managed by the Helm chart that is shipped as part of the enterprise package. The Helm chart is located in the following folder:

| Folder | jrio-at-scale-3.0.0/k8s/helm |   |
|---|---|---|
| Contents | values.yaml | The Helm chart that contains all the properties required for Jaspersoft IO At-Scale pods or services. |
| templates | Subfolder containing files for kubectl commands. These can only be installed through Helm, because the files use variables from the values.yaml file. |   |

This chapter includes the following sections:

- [Configuring the Helm Chart](configuring-the-helm-chart.md)
- [Configuring Services](configuring-services.md)
- [Configuring Scalability](configuring-scalability.md)
