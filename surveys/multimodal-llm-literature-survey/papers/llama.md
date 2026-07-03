# LLaMA

<!-- Generated from Notion by tools/sync_notion_survey.py. Edit Notion, then rerun sync. -->

## Metadata

| Field | Value |
| --- | --- |
| Year | 2023 |
| Venue | arXiv preprint |
| Status | Read |
| Topic Tags | LLM_backbone |
| Priority | Medium |
| Paper Link | [https://arxiv.org/pdf/2302.13971](https://arxiv.org/pdf/2302.13971) |
| Notion Page | [https://app.notion.com/p/38e51a93ccd78084ba83c868ddfde3ef](https://app.notion.com/p/38e51a93ccd78084ba83c868ddfde3ef) |

## Notes


## Main contribution

LLaMA said that they want to optimize for inference time performance instead of training time performance. So they say that training a smaller model on more data is a better way to optimize for inference, at scale then Chinchilla folks.

ALso they are completely open-source, using only open available data, which makes it super cool.


## Architecture / method

They gave a family of foundation models ranging from 7B to 65B, training on upto 1.4T tokens.


![image.png](../assets/llama/01-image.png)

Changes over Vaswani et al. architecture:

—Understood PreRMS norm

—Understood sppeding up inference via KV Cache

—Understood the evolution from absolute positional embeddings to relative positional embeddings to Rotationary Positional Embedding

—Understood SwiGLU and Noam Shazeer recognizing divine benevolence


## Key results

-outperformed 10 x larger GPT3 on most benchmarks

-competitive with PaLM(540 B), Chinchilla(70B)
