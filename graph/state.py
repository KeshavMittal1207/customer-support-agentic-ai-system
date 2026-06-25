from typing import Annotated
from typing_extensions import TypedDict

from langgraph.graph.message import add_messages

from agents.email.schema import EmailAnalysis
from agents.order.schema import OrderInvestigationResult
from agents.product.schema import ProductInvestigationResult
from agents.resolution.schema import FinalResolution


class CustomerSupportState(TypedDict):

    messages: Annotated[list, add_messages]

    email_subject: str
    email_body: str
    sender_email: str

    email_analysis: EmailAnalysis | None

    order_investigation: OrderInvestigationResult | None

    product_investigation: ProductInvestigationResult | None

    final_resolution: FinalResolution | None

    next_agent: str | None