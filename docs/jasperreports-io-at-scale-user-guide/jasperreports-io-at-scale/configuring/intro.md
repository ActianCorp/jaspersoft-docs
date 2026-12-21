---
title: "Configuring a Cluster in Kubernetes"
---

# Configuring a Cluster in Kubernetes

This chapter explains how to configure and optimize a Jaspersoft IO At-Scale Kubernetes cluster.

A Kubernetes cluster is managed by the Helm chart that is shipped as part of the enterprise package. The Helm chart is in the following folder:

<table markdown="1">
<tr>
<td markdown="span">Folder</td>
<td colspan="2" markdown="span">jrio-at-scale-3.0.0/k8s/helm</td>
</tr>
<tr>
<td rowspan="2" markdown="span">Contents</td>
<td markdown="span">values.yaml</td>
<td markdown="span">The Helm chart contains all the properties required for Jaspersoft IO At-Scale pods or services.</td>
</tr>
<tr>
<td markdown="span">templates</td>
<td markdown="span">Subfolder containing files for kubectl commands. These can only be installed through Helm, because the files use variables from the values.yaml file.</td>
</tr>
</table>
