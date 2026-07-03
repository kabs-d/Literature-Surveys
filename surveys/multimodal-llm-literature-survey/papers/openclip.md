# OpenCLIP

<!-- Generated from Notion by tools/sync_notion_survey.py. Edit Notion, then rerun sync. -->

## Metadata

| Field | Value |
| --- | --- |
| Year | 2023 |
| Venue | CVPR |
| Status | Read |
| Topic Tags | text-image alignment, vision encoder |
| Priority | Low |
| Paper Link | [https://arxiv.org/pdf/2212.07143](https://arxiv.org/pdf/2212.07143) |
| Notion Page | [https://app.notion.com/p/38b51a93ccd780b99ee8d123c09101c2](https://app.notion.com/p/38b51a93ccd780b99ee8d123c09101c2) |

## Notes


## Main contribution

“Larger scale improves performance across different downstream tasks”


## Problem addressed

The first systematic investigation into scaling laws for contrastive language-vision models, enabled by the release of the 5B image text pair dataset LAION-5B


## Architecture / method

—they found that on zero shot classification and robustness, in general scaling up improves performance predictably even, but its essential to realise that this needs data, model size and sample seen scaling to go hand in hand, otherwise bottleneck effects are observed while scaling

—very similar results for image retrieval tasks too given text prompts, except this time OpenCLIP actually shows better alpha (scaling coefficient) than CLIP, unlinke classification on ImageNet\

—moving on from zero shot tasks, to linear proba and finetuning based, evaluation , the common theme is essentially that scaling does indeed improve performance

—also this is my first exposure to the scaling power law, very impressive
