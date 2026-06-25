from langchain_core.tools import tool


@tool
def get_order_details(order_id: str):
    """
    Fetch order details.
    """

    return {
        "order_id": order_id,
        "status": "SHIPPED",
        "customer_id": "CUST123"
    }


@tool
def get_tracking_details(order_id: str):
    """
    Fetch shipment tracking.
    """

    return {
        "tracking_status": "IN_TRANSIT",
        "delay_days": 4
    }


@tool
def check_refund_eligibility(order_id: str):
    """
    Check refund eligibility.
    """

    return {
        "refund_eligible": True
    }


@tool
def check_replacement_eligibility(order_id: str):
    """
    Check replacement eligibility.
    """

    return {
        "replacement_eligible": False
    }