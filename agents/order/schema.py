from pydantic import BaseModel


class OrderInvestigationResult(BaseModel):

    order_id: str

    order_status: str

    tracking_status: str | None = None

    delivery_status: str | None = None

    delay_days: int | None = None

    refund_eligible: bool

    replacement_eligible: bool

    findings: str