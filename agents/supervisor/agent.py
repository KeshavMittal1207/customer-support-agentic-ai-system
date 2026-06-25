from langchain_ollama import ChatOllama

from .prompt import SUPERVISOR_PROMPT
from .schema import SupervisorDecision


llm = ChatOllama(
    model="qwen2.5-coder:latest",
    temperature=0,
)

structured_llm = llm.with_structured_output(
    SupervisorDecision
)


def invoke_supervisor(state):

    state_summary = {
        "issue_type": state.get("issue_type"),
        "order_id": state.get("order_id"),
        "product_id": state.get("product_id"),
        "investigation_result": state.get("investigation_result"),
        "final_resolution": state.get("final_resolution"),
        "customer_contacted": state.get(
            "customer_contacted",
            False
        ),
    }

    decision = structured_llm.invoke(
        [
            {
                "role": "system",
                "content": SUPERVISOR_PROMPT
            },
            {
                "role": "user",
                "content": str(state_summary)
            }
        ]
    )

    return decision