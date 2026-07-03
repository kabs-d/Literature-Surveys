# LLaVA

<!-- Generated from Notion by tools/sync_notion_survey.py. Edit Notion, then rerun sync. -->

## Metadata

| Field | Value |
| --- | --- |
| Year | 2023 |
| Venue | Neurips |
| Status | Read |
| Topic Tags | modality interface |
| Paper Link | [https://arxiv.org/pdf/2304.08485](https://arxiv.org/pdf/2304.08485) |
| Notion Page | [https://app.notion.com/p/39151a93ccd7803b95c7d5af0871955d](https://app.notion.com/p/39151a93ccd7803b95c7d5af0871955d) |

## Notes


## Main contribution

They introduced an instruction tuned mutlimodal model trained to follow use instruction

they multimodal interface they used was much simpler than that of BLIP-2’s, it was basically just a projection layer

it makes use of GPT-4 for generating instruction following data to train on


## Architecture / method

CLIP for vision encoder + projection layer + Vicuna decoder based LM


## Training data

It trained on instruction following data generated with the help of GPT-4, which also included complex reasoning tasks, and hthey trained in 2 srages:
Stage1, being pretraining on image caption data, made to look like instruction data, keeping encoder and llm frozen

Stage 2, being the main stage wehre they made use of the data generated with the help of GPT-4 and kept vicuna trainable

THeir losses were computed only on the assistane answer tokens of the input
