| setting | retriever | R@1 | R@5 | R@10 | R@20 | R@50 | reranking ms/question |
|---|---|---|---|---|---|---|---|
| per_question | hybrid:bge-small | 57.8 | 81.4 | 89.0 | 93.0 | 96.4 | - |
| per_question | hybrid:bge-small+bge-m3 | 79.6 | 91.4 | 92.8 | 95.6 | 96.4 | 150.4 |
| per_question | hybrid:bge-small+minilm | 70.6 | 86.4 | 89.8 | 92.6 | 96.4 | 12.9 |
