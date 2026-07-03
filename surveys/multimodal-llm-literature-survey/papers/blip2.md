# BLIP2

<!-- Generated from Notion by tools/sync_notion_survey.py. Edit Notion, then rerun sync. -->

## Metadata

| Field | Value |
| --- | --- |
| Year | 2023 |
| Venue | ICML |
| Status | Read |
| Topic Tags | modality interface |
| Paper Link | [https://arxiv.org/pdf/2301.12597](https://arxiv.org/pdf/2301.12597) |
| Notion Page | [https://app.notion.com/p/39051a93ccd780f190bcc2cb45700cf0](https://app.notion.com/p/39051a93ccd780f190bcc2cb45700cf0) |

## Notes


## Main contribution


![image.png](../assets/blip2/01-image.png)

Introduces the Q-Former, as a connector to bridge the gap between text and image modalities

Utilizes already pretrained strong encoders, and instead focuses on training the connector to get enhanced text informed vision tokens, through leanred query vectors, making it easy for large LLMs to work with th image data


## Architecture / method

The Q-former acts as the modality interface between the text and image modalities

Contains 32 learnable tokens that go through self attention layer along with the text tokens (both go through combined self attention) (task dependent masking)

Followed by cross attention(alternate blocks) with image encodings, thus creating an information bottleneck (compressing multiple image patches into 32 tokens)


![image.png](../assets/blip2/02-image.png)

Stage1:
consists of 3 tasks:
Image-Text Matching (binary classification task) (no masking)

Image-Text Contrastive Learning (CLIP like contrastive loss) (other modality masked)

Image grounded text Generation ( Next token prediction) ( causal text masking)


![image.png](../assets/blip2/03-image.png)

Stage2:
LLM(frozen) based training stage ( 2 methods), by prepending q-former tokens to text tokens after passing through learned linear projection
decoder only LLM (OPT):
normal causal decoder only vaswani based training

encoder decoder(Flan):
split into visual tokens + prefix text tokens ( pass into encoder), suffix text tokens (pass into decoder)


![image.png](../assets/blip2/04-image.png)


## Key results

Stronger image encoders and stronger LLMs both improve performance

performs well on zero shot vqa, image captioning,


## Limitations

Doesnt show strong incontext learning ( due to training dat
