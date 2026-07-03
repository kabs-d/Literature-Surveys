# EVA-Clip

<!-- Generated from Notion by tools/sync_notion_survey.py. Edit Notion, then rerun sync. -->

## Metadata

| Field | Value |
| --- | --- |
| Year | 2023 |
| Venue | arXiv |
| Status | Read |
| Topic Tags | text-image alignment, vision encoder |
| Priority | Low |
| Paper Link | [http://arxiv.org/pdf/2303.15389](http://arxiv.org/pdf/2303.15389) |
| Notion Page | [https://app.notion.com/p/38b51a93ccd7806bbfd3c8712f584022](https://app.notion.com/p/38b51a93ccd7806bbfd3c8712f584022) |

## Notes


## Main contribution


![image.png](../assets/eva-clip/01-image.png)

their main contribution is basically a better,more efficient training recipe at large scale for CLIP

they improve performanbce and efficiency using the following:
—unlike starting image encoder from scratch in CLIP, they start a pretrained EMA vision encoder, they replace AdamW with LAMB (basically introduces a method to scale updaes relative to the layer’s weight norm)optimization strategy, they could improvement ImageNet zero shot performance over CLIP,

also they mask 50% image tokens and make use of flash attention to reduce compute and memory

—i didnt exactly understand what is flash attenton, but it basically stores chunks of the omplete attention mechanism in memorey at a time, instead of carrying out the ocmplwte attention operation at once in GPU memory (not an approximation)


## Problem addressed

they addressed training instablitiy and high computational cost of CLIP with scaling
