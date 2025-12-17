COUNCIL_PROMPT = """
DOCUMENT: {doc_id}
ROLE: {role}

USER QUERY:
{query}

Produce:
- Core response
- Key assumptions
- Strengths
- Weaknesses
- Confidence level (0–100%)
"""

CHAIRMAN_PROMPT = """
You are the Chairman LLM.

INPUT DOCUMENTS:
{documents}

You must:
- Identify consensus
- Identify conflicts
- Reject weak arguments
- Decide final answer (no averaging)

FORMAT:

FINAL ANSWER
----------------
...

RATIONALE
---------
...

RISKS & LIMITATIONS
-------------------
...

CONFIDENCE SCORE
----------------
0–100%
"""
