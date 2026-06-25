from .agent import invoke_supervisor


def supervisor_node(state):

    decision = invoke_supervisor(state)

    return {
        "next_agent": decision.next_agent.value,
        "messages": [
            {
                "role": "assistant",
                "content": (
                    f"Routing to "
                    f"{decision.next_agent.value}"
                )
            }
        ]
    }