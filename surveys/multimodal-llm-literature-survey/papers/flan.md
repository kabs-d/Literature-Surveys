# Flan

<!-- Generated from Notion by tools/sync_notion_survey.py. Edit Notion, then rerun sync. -->

## Metadata

| Field | Value |
| --- | --- |
| Year | 2022 |
| Venue | arXiv |
| Status | Read |
| Topic Tags | LLM_backbone |
| Priority | Medium |
| Paper Link | [https://arxiv.org/pdf/2210.11416](https://arxiv.org/pdf/2210.11416) |
| Notion Page | [https://app.notion.com/p/38e51a93ccd780dca0f6f283bfaaaf74](https://app.notion.com/p/38e51a93ccd780dca0f6f283bfaaaf74) |

## Notes


## Main contribution

They determined the effects of instruction finetuning at scale, and analyzed its effects on downstream reasoning tasks. They introduced chain-of-thought tasks within instruction finetuning data, which showed improved performance on zero shot reasoning tasks

Showed better performance on reasoning with use of the phrase “let’s think step by step”


## Architecture / method

Flan is a finetuning techique which includes finetuning models on instruction tasks combined with CoT tasks, they instruction finetune with and without examples, with and without Chain of Thought tasks.


## Key results

They showed improved performance of models on reasoning tasks when finetuned using Flan. e.x. Flan PaLM
