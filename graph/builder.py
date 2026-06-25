from langgraph.graph import (
    StateGraph,
    START,
    END
)

from graph.state import CustomerSupportState

from agents.email.node import email_node
from agents.order.node import order_node
from agents.product.node import product_node
from agents.resolution.node import resolution_node

from graph.router import supervisor_router


builder = StateGraph(
    CustomerSupportState
)

builder.add_node(
    "email_agent",
    email_node
)

builder.add_node(
    "order_agent",
    order_node
)

builder.add_node(
    "product_agent",
    product_node
)

builder.add_node(
    "resolution_agent",
    resolution_node
)


builder.add_edge(
    START,
    "email_agent"
)


builder.add_conditional_edges(
    "email_agent",
    supervisor_router,
    {
        "order_agent": "order_agent",
        "product_agent": "product_agent",
        "resolution_agent": "resolution_agent"
    }
)


builder.add_conditional_edges(
    "order_agent",
    supervisor_router,
    {
        "resolution_agent": "resolution_agent"
    }
)


builder.add_conditional_edges(
    "product_agent",
    supervisor_router,
    {
        "resolution_agent": "resolution_agent"
    }
)


builder.add_edge(
    "resolution_agent",
    END
)


graph = builder.compile()