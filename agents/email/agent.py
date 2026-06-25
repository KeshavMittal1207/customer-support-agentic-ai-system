from langchain_ollama import ChatOllama

from .prompt import EMAIL_AGENT_PROMPT
from .schema import EmailAnalysis


llm = ChatOllama(
    model="minimax-m3:cloud",
    temperature=0
)

structured_llm = llm.with_structured_output(
    EmailAnalysis
)


async def analyze_email(
    email_subject: str,
    email_body: str,
    sender_email: str
):

    result = await structured_llm.ainvoke(
        [
            {
                "role": "system",
                "content": EMAIL_AGENT_PROMPT
            },
            {
                "role": "user",
                "content": f"""
Sender Email:
{sender_email}

Subject:
{email_subject}

Email Body:
{email_body}
"""
            }
        ]
    )

    return result