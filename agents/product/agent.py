from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from .prompt import PRODUCT_AGENT_PROMPT

from .tools import (
    get_product_details,
    check_warranty,
    check_replacement_stock,
    get_known_product_issues
)


llm = ChatOllama(
    model="qwen2.5-coder:latest",
    temperature=0
)

product_agent = create_agent(
    model=llm,
    tools=[
        get_product_details,
        check_warranty,
        check_replacement_stock,
        get_known_product_issues
    ],
    system_prompt=PRODUCT_AGENT_PROMPT
)