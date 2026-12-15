import pytest
from fastapi.testclient import TestClient
from app.main import create_app
from app.contract import Prediction

KEY="local-test-key-123456789"
PAYLOAD={"product_type":"M","air_temperature_k":300,"process_temperature_k":310,
         "rotational_speed_rpm":1500,"torque_nm":40,"tool_wear_min":120}

class Fake:
    def predict(self,payload):
        return Prediction(failure_score=.7,failure_detected=True,threshold=.5,model_version="fixture")

@pytest.fixture
def client():
    with TestClient(create_app(lambda:Fake(),KEY)) as c:
        yield c

def test_prediction(client):
    r=client.post("/api/v2/predict",json=PAYLOAD,headers={"X-API-Key":KEY})
    assert r.status_code==200 and r.json()["failure_detected"] is True

def test_auth(client):
    assert client.post("/api/v2/predict",json=PAYLOAD).status_code==401

@pytest.mark.parametrize("change",[{"torque_nm":-1},{"product_type":"X"},{"unknown":1}])
def test_invalid(client,change):
    assert client.post("/api/v2/predict",json={**PAYLOAD,**change},headers={"X-API-Key":KEY}).status_code==422

def test_health(client):
    assert client.get("/health/ready").status_code==200
