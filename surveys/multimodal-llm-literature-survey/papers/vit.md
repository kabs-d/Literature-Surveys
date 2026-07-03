# ViT

<!-- Generated from Notion by tools/sync_notion_survey.py. Edit Notion, then rerun sync. -->

## Metadata

| Field | Value |
| --- | --- |
| Year | 2021 |
| Venue | ICLR |
| Status | Read |
| Topic Tags | vision encoder |
| Priority | Medium |
| Paper Link | [https://arxiv.org/pdf/2010.11929](https://arxiv.org/pdf/2010.11929) |
| Notion Page | [https://app.notion.com/p/38b51a93ccd78023aa00f91d04eb2f66](https://app.notion.com/p/38b51a93ccd78023aa00f91d04eb2f66) |

## Notes


![image.png](../assets/vit/01-image.png)


## Main contribution

Extended Vaswani’s transfomer archutecture to images, by considering tokens as image patches.


## Problem addressed

Reduced computational complexity in CNNs


## Architecture / method

—interestingly they used 1d learned from scratch positional encodings for the images, i would imagine first insticnt would be to go for 2d posiitonl encodings, with some sort of spatial info encoded maybe, though did experiments to prove this

—also there is no cross attention


## Use

—these are now used to provide rich image encodings
