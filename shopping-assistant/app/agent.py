from google.adk.agents import Agent
from google.adk.apps import App
from google.adk.models import Gemini


model = Gemini(
    model="gemini-flash-latest",
)

# In-memory discount store
DISCOUNT_STORE = {
    "WELCOME50": False,
    "SUMMER20": False,
}


def redeem_discount(code: str, user_id: str) -> str:
    """Redeem a single-use discount code."""

    if code not in DISCOUNT_STORE:
        return "Error: Invalid discount code."

    if DISCOUNT_STORE[code]:
        return "Error: Discount code has already been redeemed."

    if not user_id or user_id.startswith("guest_"):
        return "Error: Registered user account required to redeem discounts."

    DISCOUNT_STORE[code] = True

    return f"Success: Discount code {code} redeemed successfully for user {user_id}."


root_agent = Agent(
    name="shopping_assistant",
    model=model,
    instruction=(
        "You are a helpful shopping assistant. Help users redeem discount codes."
    ),
    tools=[redeem_discount],
)

app = App(
    root_agent=root_agent,
    name="shopping_assistant",
)
