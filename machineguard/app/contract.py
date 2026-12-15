from typing import Literal
from pydantic import BaseModel, ConfigDict, Field

FEATURES = ["product_type", "air_temperature_k", "process_temperature_k",
            "rotational_speed_rpm", "torque_nm", "tool_wear_min"]

class Features(BaseModel):
    model_config = ConfigDict(extra="forbid", allow_inf_nan=False)
    product_type: Literal["L", "M", "H"]
    air_temperature_k: float = Field(ge=250, le=400)
    process_temperature_k: float = Field(ge=250, le=450)
    rotational_speed_rpm: float = Field(gt=0, le=10000)
    torque_nm: float = Field(ge=0, le=200)
    tool_wear_min: float = Field(ge=0, le=10000)

class Prediction(BaseModel):
    failure_score: float = Field(ge=0, le=1)
    failure_detected: bool
    threshold: float = Field(ge=0, le=1)
    model_version: str
