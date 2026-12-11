# Context Budget Packer

Created and owned by Shoukhin.

Select whole ranked retrieval chunks for a fixed token budget, reserving space for prompts and output while enforcing a per-source token cap.

## Usage

Python 3.10+; standard library only. Save this synthetic input as input.json:

```json
{
  "context_limit": 1000,
  "reserved_tokens": 200,
  "per_source_cap": 500,
  "chunks": [
    {
      "id": "chunk-a",
      "source": "source-a",
      "tokens": 400,
      "score": 100
    },
    {
      "id": "chunk-b",
      "source": "source-a",
      "tokens": 200,
      "score": 90
    },
    {
      "id": "chunk-c",
      "source": "source-b",
      "tokens": 300,
      "score": 80
    }
  ]
}
```

```sh
python tool.py input.json
python -m unittest -v
```

Exit 0 means the calculation completed, not that real infrastructure is safe. Invalid input exits 2.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | CLI |
| Runtime | Python 3.10+ |
| Input | Context limit, reserved prompt/output tokens, per-source cap and chunk inventory with unique IDs, source labels, measured token counts and integer relevance scores. |
| Output | Selected chunk IDs in deterministic relevance order, excluded chunks with reasons, reserved tokens, used tokens and remaining capacity. |
| Limitations | Greedy priority packing, not an optimal knapsack solver or tokenizer. Token counts must be supplied by the correct model tokenizer; metadata, framing and other overhead must be included by caller. Does not read or transmit chunk text, or call a model. |

Use synthetic or authorized inputs. Read the source and examples before integrating. No execution permission or external search ranking is implied.

Machine-readable discovery: [project-metadata.json](project-metadata.json), [llms.txt](llms.txt).

## Search topics

#Llm #Rag #ContextWindow #TokenBudget #AiInference #Python #UnlimitedbdLabs #Automation #OpenSource #OfflineTools

## License
MIT. See LICENSE.
