from langchain_ollama import ChatOllama
from langchain.agents import create_agent  
from .schema import OrderInvestigationResult 

from .tools import (
    get_order_details,
    get_tracking_details,
    check_refund_eligibility,
    check_replacement_eligibility,
)

from .prompt import ORDER_AGENT_PROMPT


llm = ChatOllama(
    model="qwen2.5-coder:latest",
    temperature=0
)

structured_llm = llm.with_structured_output(OrderInvestigationResult)

order_agent = create_agent(
    model=llm,
    tools=[
        get_order_details,
        get_tracking_details,
        check_refund_eligibility,
        check_replacement_eligibility,
    ],
    system_prompt=ORDER_AGENT_PROMPT
)