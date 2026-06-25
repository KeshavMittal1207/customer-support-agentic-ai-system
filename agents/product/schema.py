from pydantic import BaseModel


class ProductInvestigationResult(BaseModel):

    product_id: str

    product_name: str

    warranty_active: bool

    replacement_available: bool

    stock_available: bool

    replacement_stock_count: int

    known_issue: bool

    findings: str