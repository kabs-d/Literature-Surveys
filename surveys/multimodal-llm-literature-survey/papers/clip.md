# CLIP

<!-- Generated from Notion by tools/sync_notion_survey.py. Edit Notion, then rerun sync. -->

## Metadata

| Field | Value |
| --- | --- |
| Year | 2021 |
| Venue | ICML |
| Status | Read |
| Topic Tags | text-image alignment, vision encoder |
| Priority | Medium |
| Paper Link | [https://arxiv.org/pdf/2103.00020](https://arxiv.org/pdf/2103.00020) |
| Notion Page | [https://app.notion.com/p/38b51a93ccd78034ba39d2ce9b5583f6](https://app.notion.com/p/38b51a93ccd78034ba39d2ce9b5583f6) |

## Notes


![image.png](../assets/clip/01-image.png)


## Main contribution

introduced never seen before transfer learning capabilities on new datasets altogether (zero-shot)

instead of training a fixed classifier over a closed label set, CLIP learns a common text image embedding space introduced contrastive learning and task based performance focus more than the erstwhile representation learning focusing methods


## Architecture / method

minimized similarity between wrong image text pair and maximise similarity between correct image text pairs after encoding text and image into a common embedding space


## Key results

Show encouraging results on both task specific datasets by shownig transferable learning on zero shot eval

as well as representation learning evals thorugh linear probe evaluation

performance improves through prompt engineering


## Limitations
