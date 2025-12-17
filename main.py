from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from orchestrator import run_council
from chairman import stream_chairman
from observability import start_trace, end_trace

app = FastAPI(title="LLM Council API")

@app.post("/council/run")
def run_council_endpoint(query: str):
    trace = start_trace()

    docs = run_council(query, trace)

    def stream():
        for token in stream_chairman(docs):
            yield token
        end_trace(trace)

    return StreamingResponse(stream(), media_type="text/plain")
