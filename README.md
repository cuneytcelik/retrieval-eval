# retrieval-eval

Before you change the retrieval step of a RAG system, you need a way to tell whether it got better. This project compares three retrievers on labelled questions.

| Retriever | Idea |
| --- | --- |
| BM25 | Shared words, rare words count more. Written from scratch in about 25 lines. |
| Character n-grams | Shared parts of words, so "trade" also finds "traders" |
| Hybrid | Combines both rankings with reciprocal rank fusion |

## Run it

```bash
pip install -r requirements.txt
python evaluate.py
pytest
```

```
bm25          recall@3 0.88   mrr 0.92
              missed: Why does heating get less efficient in winter?
char n-grams  recall@3 1.00   mrr 1.00
hybrid        recall@3 0.88   mrr 0.92
              missed: Why does heating get less efficient in winter?
```

**Recall@3** is the share of relevant documents among the first three results. **MRR** shows how high the first relevant document is ranked.

## What the result shows

BM25 misses the winter question because the document says "heat" and "efficiency", not "heating" and "efficient". The n-grams find it. The hybrid does not help here: BM25 gives its unmatched documents a rank too, and that pushes the right one down. Combining two retrievers is not automatically better than the best one.

With ten documents and twelve questions, this is a demonstration of the method and not evidence for one retriever.

## Next steps

- Leave documents with a score of zero out of the fusion
- Add an embedding model as a fourth retriever
- Use a larger public dataset

## About this repository

A small demo project on synthetic data, written with the help of an AI assistant. It contains no code or data from an employer or client.

## License

MIT
