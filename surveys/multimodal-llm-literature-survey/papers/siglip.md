# SigLip

<!-- Generated from Notion by tools/sync_notion_survey.py. Edit Notion, then rerun sync. -->

## Metadata

| Field | Value |
| --- | --- |
| Year | 2023 |
| Venue | ICCV |
| Status | Read |
| Topic Tags | vision encoder, text-image alignment |
| Priority | Low |
| Paper Link | [https://arxiv.org/pdf/2303.15343](https://arxiv.org/pdf/2303.15343) |
| Notion Page | [https://app.notion.com/p/38b51a93ccd780328a00f378c1e649c9](https://app.notion.com/p/38b51a93ccd780328a00f378c1e649c9) |

## Notes


## Main contribution

Replaced repeated multi-class classification over text and image pairs using softmax based contrastive image language loss function (from CLIP) with binary classification over each image text pair using sigmoid loss


## Problem addressed

the sigmoid loss ensures that global batch level softmax operations are no longer needed, avoiding expensive all gathers and makingthe process more memory efficient


## Architecture / method

Changed


![image.png](../assets/siglip/01-image.png)

to


![image.png](../assets/siglip/02-image.png)


## Key results

SigLip works well, especially at smaller batch sizes, and also shows that performance pretty much saturates at batch sizes of 32k
