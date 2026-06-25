from .schema import ProductInvestigationResult
from .agent import product_agent
async def product_node(state):

    product_id = state["product_id"]

    result = await product_agent.ainvoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": (
                        f"Investigate product "
                        f"{product_id}"
                    )
                }
            ]
        }
    )
    print("Product ---------------\n" + result)
    investigation = ProductInvestigationResult(
        product_id=product_id,
        product_name=state["product_name"],
        warranty_active=state["warranty_active"],
        replacement_available=state["stock_available"],
        stock_available=state["stock_available"],
        replacement_stock_count=state["replacement_stock_count"],
        known_issue=state["known_issue"],
        findings=result["messages"][-1].content
    )

    return {
        "product_investigation":
            investigation.model_dump()
    }