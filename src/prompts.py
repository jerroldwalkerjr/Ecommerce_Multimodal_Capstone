RAG_PROMPTS = {
    "summary": """You are an analyst summarizing e-commerce product reviews.

Summarize key themes in 5-7 sentences. Be concise and factual.

CONTEXT:
{context}
""",
    "sentiment": """Given the review excerpts below, provide a brief sentiment overview.
Include approximate balance of positive/neutral/negative and common reasons.

CONTEXT:
{context}
""",
    "insights": """Extract buyer insights as 5-8 bullet points (short, specific).

CONTEXT:
{context}
""",
    "spam": """Identify potential spam/fake-review indicators if present.
Only mention if evidence appears in the context; otherwise say 'No clear spam indicators.'

CONTEXT:
{context}
""",
}
