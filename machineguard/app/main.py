import os
import hmac
import time
from contextlib import asynccontextmanager
from fastapi import FastAPI, Header, HTTPException, Request
from .artifact import Engine
from .contract import Features, Prediction

def create_app(engine_factory=None, api_key=None):
    @asynccontextmanager
    async def lifespan(app):
        key = api_key or os.environ.get("MG_API_KEY","")
        if len(key)<16:
            raise RuntimeError("MG_API_KEY must have at least 16 characters")
        app.state.key=key
        app.state.engine=(engine_factory or (lambda:Engine(os.environ["MG_ARTIFACT_PATH"])))()
        yield
    app=FastAPI(title="MachineGuard",version="0.1.0",lifespan=lifespan)

    @app.get("/health/live")
    def live(): return {"status":"alive"}

    @app.get("/health/ready")
    def ready(request:Request):
        if not hasattr(request.app.state,"engine"):
            raise HTTPException(503,"not ready")
        return {"status":"ready"}

    @app.post("/api/v2/predict",response_model=Prediction)
    def predict(payload:Features, request:Request, x_api_key:str|None=Header(default=None)):
        if x_api_key is None or not hmac.compare_digest(x_api_key.encode(),request.app.state.key.encode()):
            raise HTTPException(401,"invalid key")
        return request.app.state.engine.predict(payload)

    return app

app=create_app()
