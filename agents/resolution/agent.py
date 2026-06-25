from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage

from .schema import FinalResolution
from .prompt import RESOLUTION_PROMPT


llm = ChatOllama(
    model="qwen2.5-coder:latest",
    temperature=0,
)

structured_llm = llm.with_structured_output(
    FinalResolution
)


async def generate_resolution(
    email_analysis: dict | None,
    order_investigation: dict | None,
    product_investigation: dict | None,
) -> FinalResolution:
    """
    Generate final customer resolution from
    previous investigation results.
    """

    messages = [
        SystemMessage(
            content=RESOLUTION_PROMPT
        ),
        HumanMessage(
    content=f"""
ORDER INVESTIGATION

{order_investigation.model_dump_json(indent=2)}

PRODUCT INVESTIGATION

{product_investigation.model_dump_json(indent=2)}
"""
)
    ]

    resolution = await structured_llm.ainvoke(
        messages
    )

    return resolution