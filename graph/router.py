from langgraph.graph import END


def supervisor_router(state):

    if state.get("final_resolution"):
        return END

    email_analysis = state.get("email_analysis")

    if not email_analysis:
        return "email_agent"

    issue_type = email_analysis.issue_type

    order_issue_types = {
        "ORDER_DELAY",
        "ORDER_NOT_RECEIVED",
        "REFUND_REQUEST"
    }

    product_issue_types = {
        "PRODUCT_DEFECT",
        "PRODUCT_REPLACEMENT"
    }

    if (
        issue_type in order_issue_types
        and not state.get("order_investigation")
    ):
        return "order_agent"

    if (
        issue_type in product_issue_types
        and not state.get("product_investigation")
    ):
        return "product_agent"

    return "resolution_agent"