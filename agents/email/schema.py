from enum import Enum
from pydantic import BaseModel, Field


class IssueType(str, Enum):
    ORDER_DELAY = "ORDER_DELAY"
    ORDER_NOT_RECEIVED = "ORDER_NOT_RECEIVED"
    REFUND_REQUEST = "REFUND_REQUEST"
    PRODUCT_DEFECT = "PRODUCT_DEFECT"
    PRODUCT_REPLACEMENT = "PRODUCT_REPLACEMENT"
    PAYMENT_ISSUE = "PAYMENT_ISSUE"
    ACCOUNT_ISSUE = "ACCOUNT_ISSUE"
    OTHER = "OTHER"


class Urgency(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

class Customer(BaseModel):
    name : str | None = None
    email : str
    phone : str | None = None

class EmailAnalysis(BaseModel):

    customer: Customer

    issue_type: IssueType

    order_id: str | None = None

    product_name: str | None = None

    urgency: Urgency

    summary: str = Field(
        description="Short issue summary"
    )