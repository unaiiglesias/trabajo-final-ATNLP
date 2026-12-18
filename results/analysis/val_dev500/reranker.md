| setting | retriever | R@1 | R@5 | R@10 | R@20 | R@50 | reranking ms/question |
|---|---|---|---|---|---|---|---|
| full | bm25 | 45.4 | 72.2 | 79.0 | 85.2 | 90.0 | - |
| full | bm25+bge-m3 | 76.6 | 85.6 | 87.4 | 88.8 | 90.0 | 201.4 |
| full | bm25+minilm | 70.0 | 83.2 | 85.8 | 87.8 | 90.0 | 33.6 |
| full | dense:bge-small | 44.6 | 74.8 | 82.8 | 88.2 | 93.2 | - |
| full | dense:bge-small+bge-m3 | 77.0 | 88.6 | 90.0 | 92.4 | 93.2 | 216.5 |
| full | dense:bge-small+minilm | 69.2 | 84.2 | 88.2 | 91.0 | 93.2 | 33.9 |
| full | hybrid:bge-small | 53.8 | 79.8 | 86.4 | 91.0 | 94.8 | - |
| full | hybrid:bge-small+bge-m3 | 79.0 | 90.4 | 92.6 | 93.6 | 94.8 | 209.3 |
| full | hybrid:bge-small+minilm | 72.6 | 87.0 | 90.2 | 92.0 | 94.8 | 34.3 |
| full | tfidf | 39.2 | 65.8 | 73.8 | 81.8 | 89.4 | - |
| full | tfidf+bge-m3 | 73.8 | 84.8 | 86.4 | 89.0 | 89.4 | 192.0 |
| full | tfidf+minilm | 68.2 | 82.2 | 84.2 | 87.8 | 89.4 | 33.2 |
| per_question | hybrid:bge-small | 57.8 | 81.4 | 89.0 | 93.0 | 96.4 | - |
| per_question | hybrid:bge-small+bge-m3 | 79.6 | 91.4 | 92.8 | 95.6 | 96.4 | 150.4 |
| per_question | hybrid:bge-small+minilm | 70.6 | 86.4 | 89.8 | 92.6 | 96.4 | 12.9 |
