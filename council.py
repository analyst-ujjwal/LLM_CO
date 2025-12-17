from llms import analyst_llm, researcher_llm, engineer_llm, critic_llm
from prompts import COUNCIL_PROMPT
from db import SessionLocal, CouncilDoc
from observability import trace

COUNCIL = [
    ("LLM-1", "Analyst", analyst_llm()),
    ("LLM-2", "Researcher", researcher_llm()),
    ("LLM-3", "Engineer", engineer_llm()),
    ("LLM-4", "Critic", critic_llm()),
]

def run_council(query):
    db = SessionLocal()
    docs = []

    for doc_id, role, llm in COUNCIL:
        trace(role)
        prompt = COUNCIL_PROMPT.format(
            doc_id=doc_id,
            role=role,
            query=query
        )
        result = llm.invoke(prompt).content
        docs.append(result)

        db.add(CouncilDoc(role=role, content=result))

    db.commit()
    db.close()
    return docs
