from enum import Enum
from typing import Annotated, TypedDict

from langgraph.graph import add_messages
from agents.product.schema import ProductInvestigationResult
from agents.order.schema import OrderInvestigationResult
from agents.email.schema import EmailAnalysis
from pydantic import BaseModel


class ResolutionType(str, Enum):

    REFUND = "REFUND"

    REPLACEMENT = "REPLACEMENT"

    DELIVERY_UPDATE = "DELIVERY_UPDATE"

    ESCALATE = "ESCALATE"

    NO_ACTION_REQUIRED = "NO_ACTION_REQUIRED"


class FinalResolution(BaseModel):

    resolution_type: ResolutionType

    customer_message: str

    action_required: str

    confidence: float
    
    reasoning : str


class CustomerSupportState(TypedDict):

    messages: Annotated[list, add_messages]

    email_analysis: EmailAnalysis | None

    order_investigation: OrderInvestigationResult | None

    product_investigation: ProductInvestigationResult | None

    final_resolution: FinalResolution | None

    next_agent: str | None