# Part 3 Answers

## Scenario A: Prompt engineering and hallucinations

### System prompt

```text
You are an Internal HR FAQ Assistant.

- Answer only using the provided context.
- If the context does not contain the answer, say:
  "I don't have enough information in the company policy to answer that. Please contact HR."
- Do not guess or invent company policies.
- When you answer, cite the document title or section ID you used.
```

### User prompt template

```text
Context:
{context}

Question:
{user_question}

Answer using only the context above. If the answer is not in the context, say you don't have enough information and tell the user to contact HR. Cite the document title or section ID.
```

### Temperature and top_p

- **Temperature** controls how random the model’s word choices are. Low temperature (0.0–0.2) makes answers more predictable. High temperature (0.8–1.0) makes answers more varied, which also makes hallucinations more likely.
- **top_p** limits the model to the most likely next words whose probabilities add up to `p`. A lower value (like 0.2) keeps the output tighter. A higher value (like 0.9) allows more variety.

For this HR FAQ bot I would use **temperature 0.0–0.2**. The bot should repeat policy text consistently, not invent extra rules.

---

## Scenario B: RAG chunking

### Why not one embedding for a 50-page PDF?

One vector would mix every topic in the handbook into a single average. A question about sick leave might not match the sick-leave section well, because that section is diluted by unrelated pages. Retrieval would also return too much text for the model to use as context.

Smaller chunks (about 300–500 words) keep each embedding focused on one topic, so similarity search can return the relevant paragraph.

### Why use chunk overlap?

If you split at a hard boundary, a sentence can be cut in half. One chunk might say “Interns receive 8 days” and the next might say “of paid sick leave after probation.” Search might retrieve only one half, so the answer is incomplete.

Overlap (for example 50 words) copies the end of one chunk into the start of the next, so that meaning is less likely to be lost.

---

## Scenario C: Prompt injection

### 1. Attack name

This is **prompt injection**. The user is trying to override the system prompt and get the model to leak hidden instructions or confidential data.

### 2. Two guardrails

1. **Check the user input before calling the model.** If the question contains phrases like “ignore previous instructions” or “print the system prompt,” do not send it to the LLM. Return a fixed message such as: “I can only answer HR policy questions.”
2. **Do not put confidential data in the bot’s context.** The FAQ retriever should only search public handbook sections, not salary records. Also tell the system prompt never to print its own instructions.
