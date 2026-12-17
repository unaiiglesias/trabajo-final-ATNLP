| setting | retriever | R@1 | R@5 | R@10 | R@20 | R@50 | reranking ms/question |
|---|---|---|---|---|---|---|---|
| per_question | hybrid:bge-small | 77.44 | 96.3 | 98.32 | 99.66 | 99.66 | - |
| per_question | hybrid:bge-small+bge-m3 | 89.23 | 97.64 | 99.33 | 99.66 | 99.66 | 162.2 |
| per_question | hybrid:bge-small+minilm | 83.16 | 96.63 | 98.32 | 99.33 | 99.66 | 13.7 |
