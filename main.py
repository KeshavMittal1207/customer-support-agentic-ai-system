import asyncio

from graph.builder import graph


async def main():

    initial_state = {

        "messages": [],

        "email_subject": "Product arrived damaged",

        "email_body": """
Hello,

I received my iPhone 15 yesterday.

Unfortunately the display is cracked and
the speaker is also not working.

My Order ID is ORD123456.

My Phone Number is 9898989898

Please replace it as soon as possible.

Thanks,
John
""",

        "sender_email": "john@gmail.com",

        "email_analysis": None,

        "order_investigation": None,

        "product_investigation": None,

        "final_resolution": None,

        "next_agent": None,
    }

    result = await graph.ainvoke(initial_state)

    print("\n========== FINAL STATE ==========\n")

    for key, value in result.items():
        print(f"{key}:\n{value}\n")


if __name__ == "__main__":
    asyncio.run(main())