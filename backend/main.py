from fastapi import FastAPI
from fastapi.responses import StreamingResponse
import asyncio, json, datetime

app = FastAPI(title="Phone360 Intelligence Pipeline")

@app.get("/stream")
async def stream():
    async def events():
        connectors = ["HLR_Telecom", "Social_Cross", "Breaches"]
        for c in connectors:
            await asyncio.sleep(0.4)
            yield f"data: {json.dumps({'connector':c,'status':'FOUND','ts':str(datetime.datetime.utcnow())})}\n\n"
    return StreamingResponse(events(), media_type="text/event-stream")
