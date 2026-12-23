# Machine learning engineer: methods

## Training
<!-- words: train, fine-tune, finetune, обуч, дообуч, датасет -->
Fix data version, code, seed. Learn a tiny batch by heart to prove the code works, then the full set. Watch training and validation together; change one thing per run and log it. Check overlap between training and test data. Weigh quality against price of a run.

## Service with a model
<!-- words: deploy, serve, inference, latency, деплой, инференс, продакшн, внедр -->
Set limits for time, memory and price per request. The same preparation code for training and work. Start in the shadow, then a small share. Record input, output, version. Watch drift of inputs and quality on labelled samples. Have a simple fallback and a way back.

## LLM application
<!-- words: llm, rag, prompt, agent, embedding, промпт, агент, нейросет -->
Collect 30–50 real questions with right answers before tuning. Measure search apart from the answer: is the needed passage found at all. Require a reference to the source and allow "not found". Test hostile text inside documents. Count price and time per answer. Every change is run on the same set.
