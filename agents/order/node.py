from .agent import order_agent,structured_llm

async def order_node(state):


    order_id = state["order_id"]

    response = await order_agent.ainvoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": (
                        f"Investigate order "
                        f"{order_id}"
                    )
                }
            ]
        }
    )
    final_text = response["messages"][-1].content

    structured_result = await structured_llm.ainvoke(
        f"""
        Convert the investigation below into
        OrderInvestigationResult.

        Investigation:

        {final_text}
        """
    )

    return {
        "order_investigation": structured_result.model_dump()
    }