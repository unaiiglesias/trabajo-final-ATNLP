| model | mode | retriever | k | questions | answer in passages (%) | EM | F1 |
|---|---|---|---|---|---|---|---|
| Qwen3.5-2B | closed_book | - | 0 | 297 | - | 31.99 | 37.62 |
| Qwen3.5-2B | rag | per_question bm25 | 1 | 297 | 67.0 | 63.97 | 69.94 |
| Qwen3.5-2B | rag | per_question bm25 | 3 | 297 | 86.5 | 69.36 | 76.29 |
| Qwen3.5-2B | rag | per_question bm25 | 5 | 297 | 90.6 | 72.73 | 80.36 |
| Qwen3.5-2B | rag | per_question bm25 | 10 | 297 | 95.6 | 75.08 | 83.1 |
| Qwen3.5-2B | rag | per_question dense-bge-small | 1 | 297 | 69.4 | 63.97 | 69.33 |
| Qwen3.5-2B | rag | per_question dense-bge-small | 3 | 297 | 92.3 | 72.73 | 80.18 |
| Qwen3.5-2B | rag | per_question dense-bge-small | 5 | 297 | 97.0 | 77.44 | 84.13 |
| Qwen3.5-2B | rag | per_question dense-bge-small | 10 | 297 | 98.0 | 76.09 | 83.45 |
| Qwen3.5-2B | rag | per_question hybrid-bge-small | 1 | 297 | 77.4 | 67.34 | 73.92 |
| Qwen3.5-2B | rag | per_question hybrid-bge-small | 3 | 297 | 90.9 | 74.07 | 81.75 |
| Qwen3.5-2B | rag | per_question hybrid-bge-small | 5 | 297 | 96.3 | 76.09 | 84.13 |
| Qwen3.5-2B | rag | per_question hybrid-bge-small | 10 | 297 | 98.3 | 77.44 | 84.81 |
| Qwen3.5-2B | rag | per_question hybrid-bge-small+bge-m3 | 1 | 297 | 89.2 | 75.76 | 82.11 |
| Qwen3.5-2B | rag | per_question hybrid-bge-small+bge-m3 | 3 | 297 | 97.0 | 78.79 | 85.9 |
| Qwen3.5-2B | rag | per_question hybrid-bge-small+bge-m3 | 5 | 297 | 97.6 | 77.78 | 85.91 |
| Qwen3.5-2B | rag | per_question hybrid-bge-small+bge-m3 | 10 | 297 | 99.3 | 78.45 | 86.26 |
| Qwen3.5-2B | rag | per_question hybrid-bge-small+minilm | 1 | 297 | 83.2 | 71.72 | 78.37 |
| Qwen3.5-2B | rag | per_question hybrid-bge-small+minilm | 3 | 297 | 94.9 | 75.76 | 83.78 |
| Qwen3.5-2B | rag | per_question hybrid-bge-small+minilm | 5 | 297 | 96.6 | 76.43 | 84.75 |
| Qwen3.5-2B | rag | per_question hybrid-bge-small+minilm | 10 | 297 | 98.3 | 76.09 | 84.39 |
| Qwen3.5-2B | oracle | - | 1 | 297 | 99.7 | 74.75 | 82.45 |
| Qwen3.5-2B | oracle | - | 3 | 297 | 99.7 | 80.47 | 87.67 |
| Qwen3.5-2B | oracle | - | 5 | 297 | 99.7 | 81.48 | 89.08 |
| Qwen3.5-2B | oracle | - | 10 | 297 | 99.7 | 81.82 | 88.91 |
| Qwen3.5-4B | closed_book | - | 0 | 297 | - | 53.2 | 57.83 |
| Qwen3.5-4B | rag | per_question bm25 | 1 | 297 | 67.0 | 71.72 | 78.48 |
| Qwen3.5-4B | rag | per_question bm25 | 3 | 297 | 86.5 | 77.78 | 84.99 |
| Qwen3.5-4B | rag | per_question bm25 | 5 | 297 | 90.6 | 80.81 | 87.6 |
| Qwen3.5-4B | rag | per_question bm25 | 10 | 297 | 95.6 | 82.15 | 89.02 |
| Qwen3.5-4B | rag | per_question dense-bge-small | 1 | 297 | 69.4 | 69.7 | 76.37 |
| Qwen3.5-4B | rag | per_question dense-bge-small | 3 | 297 | 92.3 | 78.79 | 86.12 |
| Qwen3.5-4B | rag | per_question dense-bge-small | 5 | 297 | 97.0 | 81.82 | 88.78 |
| Qwen3.5-4B | rag | per_question dense-bge-small | 10 | 297 | 98.0 | 81.82 | 88.54 |
| Qwen3.5-4B | rag | per_question hybrid-bge-small | 1 | 297 | 77.4 | 74.75 | 82.54 |
| Qwen3.5-4B | rag | per_question hybrid-bge-small | 3 | 297 | 90.9 | 79.12 | 86.98 |
| Qwen3.5-4B | rag | per_question hybrid-bge-small | 5 | 297 | 96.3 | 79.46 | 87.36 |
| Qwen3.5-4B | rag | per_question hybrid-bge-small | 10 | 297 | 98.3 | 81.48 | 89.34 |
| Qwen3.5-4B | rag | per_question hybrid-bge-small+bge-m3 | 1 | 297 | 89.2 | 78.11 | 85.72 |
| Qwen3.5-4B | rag | per_question hybrid-bge-small+bge-m3 | 3 | 297 | 97.0 | 81.48 | 89.21 |
| Qwen3.5-4B | rag | per_question hybrid-bge-small+bge-m3 | 5 | 297 | 97.6 | 81.82 | 88.89 |
| Qwen3.5-4B | rag | per_question hybrid-bge-small+bge-m3 | 10 | 297 | 99.3 | 82.49 | 89.71 |
| Qwen3.5-4B | rag | per_question hybrid-bge-small+minilm | 1 | 297 | 83.2 | 76.43 | 83.79 |
| Qwen3.5-4B | rag | per_question hybrid-bge-small+minilm | 3 | 297 | 94.9 | 82.15 | 88.99 |
| Qwen3.5-4B | rag | per_question hybrid-bge-small+minilm | 5 | 297 | 96.6 | 82.15 | 89.72 |
| Qwen3.5-4B | rag | per_question hybrid-bge-small+minilm | 10 | 297 | 98.3 | 82.83 | 90.18 |
| Qwen3.5-4B | oracle | - | 1 | 297 | 99.7 | 79.46 | 87.19 |
| Qwen3.5-4B | oracle | - | 3 | 297 | 99.7 | 82.83 | 90.84 |
| Qwen3.5-4B | oracle | - | 5 | 297 | 99.7 | 84.18 | 92.15 |
| Qwen3.5-4B | oracle | - | 10 | 297 | 99.7 | 83.84 | 91.69 |
| gemma-4-E2B-it | closed_book | - | 0 | 297 | - | 46.8 | 51.86 |
| gemma-4-E2B-it | rag | per_question bm25 | 1 | 297 | 67.0 | 65.32 | 72.63 |
| gemma-4-E2B-it | rag | per_question bm25 | 3 | 297 | 86.5 | 71.38 | 79.49 |
| gemma-4-E2B-it | rag | per_question bm25 | 5 | 297 | 90.6 | 73.74 | 80.85 |
| gemma-4-E2B-it | rag | per_question bm25 | 10 | 297 | 95.6 | 75.42 | 83.51 |
| gemma-4-E2B-it | rag | per_question dense-bge-small | 1 | 297 | 69.4 | 66.67 | 73.3 |
| gemma-4-E2B-it | rag | per_question dense-bge-small | 3 | 297 | 92.3 | 73.74 | 81.37 |
| gemma-4-E2B-it | rag | per_question dense-bge-small | 5 | 297 | 97.0 | 74.75 | 83.72 |
| gemma-4-E2B-it | rag | per_question dense-bge-small | 10 | 297 | 98.0 | 73.74 | 81.88 |
| gemma-4-E2B-it | rag | per_question hybrid-bge-small | 1 | 297 | 77.4 | 69.36 | 77.24 |
| gemma-4-E2B-it | rag | per_question hybrid-bge-small | 3 | 297 | 90.9 | 70.71 | 79.88 |
| gemma-4-E2B-it | rag | per_question hybrid-bge-small | 5 | 297 | 96.3 | 73.4 | 82.07 |
| gemma-4-E2B-it | rag | per_question hybrid-bge-small | 10 | 297 | 98.3 | 75.08 | 83.87 |
| gemma-4-E2B-it | rag | per_question hybrid-bge-small+bge-m3 | 1 | 297 | 89.2 | 75.76 | 83.63 |
| gemma-4-E2B-it | rag | per_question hybrid-bge-small+bge-m3 | 3 | 297 | 97.0 | 78.11 | 86.19 |
| gemma-4-E2B-it | rag | per_question hybrid-bge-small+bge-m3 | 5 | 297 | 97.6 | 77.44 | 85.47 |
| gemma-4-E2B-it | rag | per_question hybrid-bge-small+bge-m3 | 10 | 297 | 99.3 | 78.11 | 86.34 |
| gemma-4-E2B-it | rag | per_question hybrid-bge-small+minilm | 1 | 297 | 83.2 | 72.05 | 79.35 |
| gemma-4-E2B-it | rag | per_question hybrid-bge-small+minilm | 3 | 297 | 94.9 | 75.76 | 84.38 |
| gemma-4-E2B-it | rag | per_question hybrid-bge-small+minilm | 5 | 297 | 96.6 | 75.42 | 84.29 |
| gemma-4-E2B-it | rag | per_question hybrid-bge-small+minilm | 10 | 297 | 98.3 | 76.77 | 85.8 |
| gemma-4-E2B-it | oracle | - | 1 | 297 | 99.7 | 76.09 | 85.53 |
| gemma-4-E2B-it | oracle | - | 3 | 297 | 99.7 | 75.76 | 85.57 |
| gemma-4-E2B-it | oracle | - | 5 | 297 | 99.7 | 79.12 | 87.03 |
| gemma-4-E2B-it | oracle | - | 10 | 297 | 99.7 | 79.12 | 87.34 |
