---
title: "Dimensions"
---

# Dimensions

Dimensions contain the qualitative labels that characterize the cube’s data. For example, the PRODUCT dimension contains characteristics such as PRODUCT FAMILY and PRODUCT DEPARTMENT.

A dimension is organized hierarchically; each level of the hierarchy represents the next level of granularity in the dimension. For example, [Hierarchy for the FoodMart Cube](#getting_started_4069679168_1006156) depicts the PRODUCT dimension, which has six levels. Each level except the bottom level is the parent of the level below it. You can also say that each level except the top level is the child of the level above it.

For example, PRODUCT FAMILY is the parent of the PRODUCT DEPARTMENT, which is the parent of PRODUCT CATEGORY. The most granular level is the PRODUCT NAME. It represents a specific product, such as *ADJ Rosy Sunglasses*.

<figure markdown="span">
  ![](../../assets/content/resources/images/ja-ug-getting-workbench-6levels_269x137.png)
  <figcaption markdown="span">*Figure 2:* <a id="getting_started_4069679168_1006156"></a>Hierarchy for the FoodMart Cube</figcaption>
</figure>
