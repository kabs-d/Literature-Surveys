# Qwen

<!-- Generated from Notion by tools/sync_notion_survey.py. Edit Notion, then rerun sync. -->

## Metadata

| Field | Value |
| --- | --- |
| Year | 2023 |
| Venue | arXiv |
| Status | Read First Pass |
| Topic Tags | LLM_backbone |
| Paper Link | [https://arxiv.org/pdf/2309.16609](https://arxiv.org/pdf/2309.16609) |
| Notion Page | [https://app.notion.com/p/39051a93ccd780038d4af8f302459c56](https://app.notion.com/p/39051a93ccd780038d4af8f302459c56) |

## Notes


## Main contribution

Introduces a family of open source base language models,  having multilingual capbility, with chat aligned and math and code models as well


## Architecture / method

Untied embedding and projection matrices, for richer representation at cost of more memory cost

—Bias removed in most layers expcet QKV attention operation layers

Made some modifications to enable long context ahandling:
—Understood the evolution from RoPE to position interpolation to NTK aware interpolation to dynamic NTK aware interpolation, to basically reduce unseen position embeddings when handling longer context

—Log N scaling to handle unstable attention values as context grows
—Window attention: smaller window in lower layers, larger window in higher layers, for reducing attention cost

Trained on 3T tokens

—-RLHF remaining
