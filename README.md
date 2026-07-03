# Literature Surveys

A GitHub-readable mirror of literature survey notes.

Notion is the editing source for the surveys in this repository. Run the sync tool to refresh the Markdown, CSV, JSON, and local assets from the source Notion database.

## Surveys

| Survey | Notes | Data |
| --- | --- | --- |
| Multimodal LLM Literature Survey | [README](surveys/multimodal-llm-literature-survey/README.md) | [CSV](surveys/multimodal-llm-literature-survey/papers.csv), [JSON](surveys/multimodal-llm-literature-survey/papers.json) |

## Sync

```powershell
python tools/sync_notion_survey.py surveys/multimodal-llm-literature-survey/survey.config.json
```

