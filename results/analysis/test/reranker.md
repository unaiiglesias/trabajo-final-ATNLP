| setting | retriever | R@1 | R@5 | R@10 | R@20 | R@50 | reranking ms/question |
|---|---|---|---|---|---|---|---|
| full | bm25 | 67.34 | 90.57 | 93.94 | 97.31 | 98.99 | - |
| full | bm25+bge-m3 | 89.23 | 98.65 | 98.65 | 98.99 | 98.99 | 211.6 |
| full | bm25+minilm | 82.15 | 96.63 | 97.31 | 98.32 | 98.99 | 35.6 |
| full | dense:bge-small | 60.27 | 90.24 | 95.62 | 98.32 | 99.33 | - |
| full | dense:bge-small+bge-m3 | 91.25 | 99.33 | 99.33 | 99.33 | 99.33 | 225.8 |
| full | dense:bge-small+minilm | 84.85 | 97.31 | 98.65 | 99.33 | 99.33 | 35.8 |
| full | hybrid:bge-small | 73.74 | 93.94 | 97.31 | 99.33 | 99.66 | - |
| full | hybrid:bge-small+bge-m3 | 90.24 | 99.33 | 99.66 | 99.66 | 99.66 | 220.6 |
| full | hybrid:bge-small+minilm | 83.16 | 97.31 | 98.99 | 99.33 | 99.66 | 35.7 |
| full | tfidf | 53.54 | 84.18 | 90.24 | 95.62 | 98.99 | - |
| full | tfidf+bge-m3 | 88.55 | 97.64 | 98.32 | 98.99 | 98.99 | 203.3 |
| full | tfidf+minilm | 80.81 | 95.62 | 97.31 | 98.65 | 98.99 | 33.1 |
| per_question | hybrid:bge-small | 77.44 | 96.3 | 98.32 | 99.66 | 99.66 | - |
| per_question | hybrid:bge-small+bge-m3 | 89.23 | 97.64 | 99.33 | 99.66 | 99.66 | 162.2 |
| per_question | hybrid:bge-small+minilm | 83.16 | 96.63 | 98.32 | 99.33 | 99.66 | 13.7 |
