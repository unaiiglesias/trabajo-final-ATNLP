| model | mode | retriever | k | questions | answer in passages (%) | EM | F1 |
|---|---|---|---|---|---|---|---|
| Qwen3.5-2B | closed_book | - | 0 | 500 | - | 19.6 | 24.31 |
| Qwen3.5-2B | rag | per_question bm25 | 1 | 500 | 44.6 | 41.8 | 48.14 |
| Qwen3.5-2B | rag | per_question bm25 | 3 | 500 | 67.0 | 56.6 | 62.36 |
| Qwen3.5-2B | rag | per_question bm25 | 5 | 500 | 75.4 | 58.8 | 64.39 |
| Qwen3.5-2B | rag | per_question bm25 | 10 | 500 | 84.0 | 63.0 | 68.87 |
| Qwen3.5-2B | rag | per_question dense-bge-small | 1 | 500 | 52.6 | 45.0 | 50.95 |
| Qwen3.5-2B | rag | per_question dense-bge-small | 3 | 500 | 75.4 | 53.2 | 59.05 |
| Qwen3.5-2B | rag | per_question dense-bge-small | 5 | 500 | 82.8 | 59.2 | 65.3 |
| Qwen3.5-2B | rag | per_question dense-bge-small | 10 | 500 | 90.2 | 62.8 | 69.36 |
| Qwen3.5-2B | rag | per_question hybrid-bge-small | 1 | 500 | 57.8 | 48.4 | 54.49 |
| Qwen3.5-2B | rag | per_question hybrid-bge-small | 3 | 500 | 75.4 | 57.6 | 63.31 |
| Qwen3.5-2B | rag | per_question hybrid-bge-small | 5 | 500 | 81.4 | 62.8 | 67.73 |
| Qwen3.5-2B | rag | per_question hybrid-bge-small | 10 | 500 | 89.2 | 64.4 | 70.7 |
| Qwen3.5-2B | rag | per_question hybrid-bge-small+bge-m3 | 1 | 500 | 79.6 | 63.2 | 69.63 |
| Qwen3.5-2B | rag | per_question hybrid-bge-small+bge-m3 | 3 | 500 | 88.2 | 64.8 | 72.02 |
| Qwen3.5-2B | rag | per_question hybrid-bge-small+bge-m3 | 5 | 500 | 91.4 | 65.0 | 71.43 |
| Qwen3.5-2B | rag | per_question hybrid-bge-small+bge-m3 | 10 | 500 | 92.8 | 66.2 | 72.25 |
| Qwen3.5-2B | rag | per_question hybrid-bge-small+minilm | 1 | 500 | 70.6 | 58.6 | 65.01 |
| Qwen3.5-2B | rag | per_question hybrid-bge-small+minilm | 3 | 500 | 82.8 | 63.0 | 69.16 |
| Qwen3.5-2B | rag | per_question hybrid-bge-small+minilm | 5 | 500 | 86.4 | 64.0 | 70.38 |
| Qwen3.5-2B | rag | per_question hybrid-bge-small+minilm | 10 | 500 | 89.8 | 65.8 | 71.99 |
| Qwen3.5-2B | oracle | - | 1 | 500 | 97.6 | 66.4 | 71.7 |
| Qwen3.5-2B | oracle | - | 3 | 500 | 97.6 | 72.0 | 77.23 |
| Qwen3.5-2B | oracle | - | 5 | 500 | 97.6 | 71.6 | 77.26 |
| Qwen3.5-2B | oracle | - | 10 | 500 | 97.6 | 71.6 | 77.54 |
| Qwen3.5-4B | closed_book | - | 0 | 500 | - | 36.8 | 41.53 |
| Qwen3.5-4B | rag | per_question bm25 | 1 | 500 | 44.6 | 54.8 | 60.9 |
| Qwen3.5-4B | rag | per_question bm25 | 3 | 500 | 67.0 | 64.2 | 69.86 |
| Qwen3.5-4B | rag | per_question bm25 | 5 | 500 | 75.4 | 67.6 | 73.39 |
| Qwen3.5-4B | rag | per_question bm25 | 10 | 500 | 84.0 | 71.0 | 77.12 |
| Qwen3.5-4B | rag | per_question dense-bge-small | 1 | 500 | 52.6 | 56.8 | 62.62 |
| Qwen3.5-4B | rag | per_question dense-bge-small | 3 | 500 | 75.4 | 64.8 | 70.63 |
| Qwen3.5-4B | rag | per_question dense-bge-small | 5 | 500 | 82.8 | 68.0 | 73.9 |
| Qwen3.5-4B | rag | per_question dense-bge-small | 10 | 500 | 90.2 | 72.0 | 78.52 |
| Qwen3.5-4B | rag | per_question hybrid-bge-small | 1 | 500 | 57.8 | 59.2 | 65.76 |
| Qwen3.5-4B | rag | per_question hybrid-bge-small | 3 | 500 | 75.4 | 67.4 | 73.38 |
| Qwen3.5-4B | rag | per_question hybrid-bge-small | 5 | 500 | 81.4 | 69.0 | 75.39 |
| Qwen3.5-4B | rag | per_question hybrid-bge-small | 10 | 500 | 89.2 | 72.6 | 78.91 |
| Qwen3.5-4B | rag | per_question hybrid-bge-small+bge-m3 | 1 | 500 | 79.6 | 68.4 | 74.74 |
| Qwen3.5-4B | rag | per_question hybrid-bge-small+bge-m3 | 3 | 500 | 88.2 | 73.0 | 79.51 |
| Qwen3.5-4B | rag | per_question hybrid-bge-small+bge-m3 | 5 | 500 | 91.4 | 73.4 | 79.87 |
| Qwen3.5-4B | rag | per_question hybrid-bge-small+bge-m3 | 10 | 500 | 92.8 | 71.8 | 78.93 |
| Qwen3.5-4B | rag | per_question hybrid-bge-small+minilm | 1 | 500 | 70.6 | 65.6 | 72.28 |
| Qwen3.5-4B | rag | per_question hybrid-bge-small+minilm | 3 | 500 | 82.8 | 71.6 | 77.55 |
| Qwen3.5-4B | rag | per_question hybrid-bge-small+minilm | 5 | 500 | 86.4 | 72.0 | 78.92 |
| Qwen3.5-4B | rag | per_question hybrid-bge-small+minilm | 10 | 500 | 89.8 | 72.6 | 79.63 |
| Qwen3.5-4B | oracle | - | 1 | 500 | 97.6 | 73.8 | 79.46 |
| Qwen3.5-4B | oracle | - | 3 | 500 | 97.6 | 76.4 | 82.29 |
| Qwen3.5-4B | oracle | - | 5 | 500 | 97.6 | 76.6 | 82.5 |
| Qwen3.5-4B | oracle | - | 10 | 500 | 97.6 | 77.0 | 83.08 |
| gemma-4-E2B-it | closed_book | - | 0 | 500 | - | 30.2 | 35.33 |
| gemma-4-E2B-it | rag | per_question bm25 | 1 | 500 | 44.6 | 44.8 | 52.5 |
| gemma-4-E2B-it | rag | per_question bm25 | 3 | 500 | 67.0 | 55.2 | 62.18 |
| gemma-4-E2B-it | rag | per_question bm25 | 5 | 500 | 75.4 | 57.0 | 63.59 |
| gemma-4-E2B-it | rag | per_question bm25 | 10 | 500 | 84.0 | 60.8 | 67.27 |
| gemma-4-E2B-it | rag | per_question dense-bge-small | 1 | 500 | 52.6 | 49.2 | 56.19 |
| gemma-4-E2B-it | rag | per_question dense-bge-small | 3 | 500 | 75.4 | 58.0 | 63.81 |
| gemma-4-E2B-it | rag | per_question dense-bge-small | 5 | 500 | 82.8 | 61.2 | 67.59 |
| gemma-4-E2B-it | rag | per_question dense-bge-small | 10 | 500 | 90.2 | 66.4 | 72.62 |
| gemma-4-E2B-it | rag | per_question hybrid-bge-small | 1 | 500 | 57.8 | 50.6 | 57.85 |
| gemma-4-E2B-it | rag | per_question hybrid-bge-small | 3 | 500 | 75.4 | 60.2 | 66.57 |
| gemma-4-E2B-it | rag | per_question hybrid-bge-small | 5 | 500 | 81.4 | 62.6 | 69.12 |
| gemma-4-E2B-it | rag | per_question hybrid-bge-small | 10 | 500 | 89.2 | 66.2 | 72.51 |
| gemma-4-E2B-it | rag | per_question hybrid-bge-small+bge-m3 | 1 | 500 | 79.6 | 64.4 | 70.74 |
| gemma-4-E2B-it | rag | per_question hybrid-bge-small+bge-m3 | 3 | 500 | 88.2 | 66.4 | 73.04 |
| gemma-4-E2B-it | rag | per_question hybrid-bge-small+bge-m3 | 5 | 500 | 91.4 | 65.6 | 72.66 |
| gemma-4-E2B-it | rag | per_question hybrid-bge-small+bge-m3 | 10 | 500 | 92.8 | 64.2 | 71.04 |
| gemma-4-E2B-it | rag | per_question hybrid-bge-small+minilm | 1 | 500 | 70.6 | 58.2 | 66.0 |
| gemma-4-E2B-it | rag | per_question hybrid-bge-small+minilm | 3 | 500 | 82.8 | 63.2 | 70.06 |
| gemma-4-E2B-it | rag | per_question hybrid-bge-small+minilm | 5 | 500 | 86.4 | 64.4 | 70.93 |
| gemma-4-E2B-it | rag | per_question hybrid-bge-small+minilm | 10 | 500 | 89.8 | 66.2 | 73.36 |
| gemma-4-E2B-it | oracle | - | 1 | 500 | 97.6 | 67.0 | 72.12 |
| gemma-4-E2B-it | oracle | - | 3 | 500 | 97.6 | 71.2 | 77.54 |
| gemma-4-E2B-it | oracle | - | 5 | 500 | 97.6 | 71.8 | 78.17 |
| gemma-4-E2B-it | oracle | - | 10 | 500 | 97.6 | 71.0 | 77.62 |
