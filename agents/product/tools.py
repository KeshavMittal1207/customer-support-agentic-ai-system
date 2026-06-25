from langchain_core.tools import tool


@tool
def get_product_details(product_id: str):
    """
    Get product information.
    """

    return {
        "product_id": product_id,
        "product_name": "iPhone 15"
    }


@tool
def check_warranty(product_id: str):
    """
    Check warranty status.
    """

    return {
        "warranty_active": True
    }


@tool
def check_replacement_stock(product_id: str):
    """
    Check replacement inventory.
    """

    return {
        "stock_available": True,
        "replacement_stock_count": 24
    }


@tool
def get_known_product_issues(product_id: str):
    """
    Fetch known product issues.
    """

    return {
        "known_issue": False
    }