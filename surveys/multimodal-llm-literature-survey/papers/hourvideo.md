# HourVideo

<!-- Generated from Notion by tools/sync_notion_survey.py. Edit Notion, then rerun sync. -->

## Metadata

| Field | Value |
| --- | --- |
| Year | 2024 |
| Venue | NeurIPS |
| Status | Read First Pass |
| Topic Tags | benchmark |
| Priority | High |
| Paper Link | [https://hourvideo.stanford.edu/](https://hourvideo.stanford.edu/) |
| Notion Page | [https://app.notion.com/p/38b51a93ccd780a9bcddd1f0525e8539](https://app.notion.com/p/38b51a93ccd780a9bcddd1f0525e8539) |

## Notes


## Main contribution

Provides a benchmark, specifically for long video understanding, highlighting that while there is a lot of existing research on short video understanding by models, there isnt as much on long video understainding.  They provide a comprehensive set of MCQs ( 5 options) for each long video (20-120) mins.

Point out that frontier language based models provide slightly better than random chance, and even frontier native multimodal models of the time (Gemini 1.5 pro) performs poorly ( around 37%) in comparion to human experts (around 85%), this exposes a huge gap.


## Problem addressed

mainly long range temporal understanding of videos, they have tests for summarizing, navigation, perception based tasks, visual reasoning tasks in their dataset


## Architecture / method

They evaluate different types of models, blind LLMs ( LLMs which are explicitly told to ignore visual data, socratic models ( utilize short video understanding to generate captions of shorter videos, and then use those captions to feed to LLMs), and also native multimodal models


## My doubts

They have included ablations on batched vs non-batched MCQs, although the difference is small, but they have only tested on a smaller subset of the data, it is possible that this might help text based LLMs, especially the options in the MCQs

in socratic LLM, evaluation, since captioning is done by language mdels, these models could be introducing bias in the captions, so it cant be said that those evaluations are purely done on the videos


## Relevance to my work

using this dataset, my first thoughts were teh following in hope of bringing more clarity on the internals of the models, while trying to answer long video understanding based questions:

— make an attempt to conceretly locate which parts of a video is being used by the video to arrive at answers ( since some hour video vides have relevant timestamps)

m1: split video into temporal windows, mask or hide temporal chunks, and check difference in answring

m2: with open VLMS, measure attention mass between answer tokens, and visual window tokens, see if it is somewhat uniformly distirbuted or skewed, this could expose failures

m3: if certain windows tend to show more impotance than others, check difference of answers with full video v/s with those top k chunks ( pca dim red inspired this)

— try to analyze hidden representations across layers of models, y

m1: use cosine similarity/rank to analyze reperesentation similarity /quality and determine persistance of windows in the video in depeer layers, check whether peaks occur at relevant timestamps

— try to verify graph like structures in representations for navigation like questions in the embedidng space of model

m1: use topological metrics to determine whether close temporal incidents prserve closeness in the representation space

m2: whther navigation question traverse this representation graph
