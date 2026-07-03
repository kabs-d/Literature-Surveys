# Flamingo

<!-- Generated from Notion by tools/sync_notion_survey.py. Edit Notion, then rerun sync. -->

## Metadata

| Field | Value |
| --- | --- |
| Year | 2022 |
| Venue | Neurips |
| Status | Read |
| Paper Link | [https://arxiv.org/pdf/2204.14198](https://arxiv.org/pdf/2204.14198) |
| Notion Page | [https://app.notion.com/p/39151a93ccd780b4aed5f5503b06bc49](https://app.notion.com/p/39151a93ccd780b4aed5f5503b06bc49) |

## Notes


## Main contribution

extends few shot learning to multimodal models


## Architecture / method

—uses fixed number of tokens learned qurey tokens using cross attention to convert image into tokens

—introduces the GATED XATTN-DENSE layers to act as a modality interface, they dontjust prepend tokens, they use  cross attention between image and textual input

—each text token attends to only most recent image , in gated xattn layers, although in llm layers, there is no such masking, therefore retains prrevious data , allowing for good few shot performance


## Training data

interleaved data is crucial for their framework


## Key results

they find that un-freezing the llm layers lead to what they interpret as catastrophic forgetting of thos layers, interesting because llava had unfrozen their llm
