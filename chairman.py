from llms import chairman_llm
from prompts import CHAIRMAN_PROMPT
from db import SessionLocal, FinalDecision

def stream_chairman(docs):
    llm = chairman_llm(streaming=True)
    prompt = CHAIRMAN_PROMPT.format(documents="\n\n".join(docs))

    final_text = ""
    for chunk in llm.stream(prompt):
        if chunk.content:
            final_text += chunk.content
            yield chunk.content

    # Persist result
    db = SessionLocal()
    db.add(FinalDecision(content=final_text, confidence=90))
    db.commit()
    db.close()
