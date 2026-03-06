
import asyncio
from dataclasses import dataclass

@dataclass
class MessageResponse:
    text: str
    confidence: float
    suggested_action: str
    error: str | None

async def mock_ai_call(message):
    await asyncio.sleep(1)
    return "Please restart your router. If issue continues contact support.", 0.87

async def handle_message(customer_message: str, customer_id: str, channel: str):

    if not customer_message.strip():
        return MessageResponse("",0,"","Empty message")

    try:
        text, confidence = await mock_ai_call(customer_message)
        return MessageResponse(
            text=text,
            confidence=confidence,
            suggested_action="troubleshoot_network",
            error=None
        )
    except Exception as e:
        return MessageResponse("",0,"",str(e))

if __name__ == "__main__":
    import asyncio
    result = asyncio.run(handle_message("My internet is slow","123","chat"))
    print(result)
