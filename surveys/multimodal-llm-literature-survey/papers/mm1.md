# MM1

<!-- Generated from Notion by tools/sync_notion_survey.py. Edit Notion, then rerun sync. -->

## Metadata

| Field | Value |
| --- | --- |
| Year | 2024 |
| Venue | ECCV |
| Status | Read |
| Topic Tags | ablation |
| Paper Link | [https://arxiv.org/pdf/2403.09611](https://arxiv.org/pdf/2403.09611) |
| Notion Page | [https://app.notion.com/p/39151a93ccd780acbb1bf332de426166](https://app.notion.com/p/39151a93ccd780acbb1bf332de426166) |

## Notes


## Main contribution

this paper is an ablation study conducted over things like:
visual encoders, image resolution, number of tokens, vision language connector, dense vs MoE

for the connectr they compare: avg pool, attention pool, convolutional/resnet and what they land on is that resolution and no. of tokens matters more than psrituclar method

for the encoder, they compare CLIP styled contrastive and reconstructive too ( havent seen this before), in an attempt to preserve dense imformation, but they found that image resolution is the most important part, CLIP stays competitive

for pretraining data, they use captoned data, interleaved image text datam text only data, they find that a good mix of the image text data and also presence of text only data is the best choice, caption data encourages zero shot performane, interleaved data preserves few shot/in context performance, text only data preserves language ability,

they found MoE in the language model ffn layers improves performance

they also prove the importance of SFT along with large scale multimodsal pretraining
