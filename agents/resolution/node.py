from .agent import generate_resolution


async def resolution_node(state):

    resolution = await generate_resolution(
        email_analysis=state.get(
            "email_analysis"
        ),
        order_investigation=state.get(
            "order_investigation"
        ),
        product_investigation=state.get(
            "product_investigation"
        )
    )

    return {
        "final_resolution":
            resolution.model_dump()
    }