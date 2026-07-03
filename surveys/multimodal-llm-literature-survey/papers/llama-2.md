# LLaMA 2

<!-- Generated from Notion by tools/sync_notion_survey.py. Edit Notion, then rerun sync. -->

## Metadata

| Field | Value |
| --- | --- |
| Year | 2023 |
| Venue | arXiv |
| Status | Read First Pass |
| Topic Tags | LLM_backbone |
| Paper Link | [https://arxiv.org/pdf/2307.09288](https://arxiv.org/pdf/2307.09288) |
| Notion Page | [https://app.notion.com/p/38e51a93ccd7806fae61dba05077d19e](https://app.notion.com/p/38e51a93ccd7806fae61dba05077d19e) |

## Notes


## Main contribution

Improved upon LLaMA 1 , trained on more data, added grouped query attention for larger models, doubled context length

Doubled context length from 2k to 4k tokens from LLaMA1 to 2


## Problem addressed


## Architecture / method

Introdiced grouped query atention in their large models
—Understood the evolution from multi head attention to multi query attention to group query attention

—Saw Noam Shazeer’s calculations on computation v/s memory access time complexities and understood the motivation behind moving to multi-query attention after introduction of KV caches

—RLHF pending


## Training data

Provided a detailed open description of chat fine-tuning, RLHF, and safety alignment.

RLHF and safety alignemnt pending
