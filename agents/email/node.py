from .agent import analyze_email


async def email_node(state):

    result = await analyze_email(
        email_subject=state["email_subject"],
        email_body=state["email_body"],
        sender_email=state["sender_email"]
    )
    print(result)
    return {

        "customer_phone": result.customer_phone,

        "customer_name": result.customer_name,

        "issue_type": result.issue_type.value,

        "order_id": result.order_id,

        "product_name": result.product_name,

        "urgency": result.urgency.value,

        "email_summary": result.summary,

        "messages": [
            {
                "role": "assistant",
                "content": (
                    f"Email analyzed. "
                    f"Issue={result.issue_type.value}"
                )
            }
        ]
    }