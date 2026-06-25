from enum import Enum
from pydantic import BaseModel, Field


class NextAgent(str, Enum):
    EMAIL = "email_agent"
    ORDER = "order_agent"
    PRODUCT = "product_agent"
    RESOLUTION = "resolution_agent"
    VOICE = "voice_agent"
    END = "END"


class SupervisorDecision(BaseModel):
    next_agent: NextAgent = Field(
        description="Agent that should execute next"
    )

    reason: str = Field(
        description="Reason for routing"
    )