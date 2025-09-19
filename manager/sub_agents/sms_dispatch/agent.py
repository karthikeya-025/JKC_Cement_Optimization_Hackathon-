from dotenv import load_dotenv
from google.adk.agents import Agent
from pydantic import BaseModel, Field
from typing import Literal
from twilio.rest import Client
import os

load_dotenv()

# Mapping of roles to mobile numbers
roles = {
    "operator": "+916303005452",
    "engineer": "+916303005452",
    "technician": "+916303005452"
}
# Twilio credentials (replace with your real ones)
ACCOUNT_SID = os.getenv("ACCOUNT_SID")  # Your Twilio Account SID
AUTH_TOKEN = os.getenv("AUTH_TOKEN")  # Your Twilio Auth Token
FROM_NUMBER = os.getenv("FROM_NUMBER")  # Your Twilio phone number

client = Client(ACCOUNT_SID, AUTH_TOKEN)

class SMSRequest(BaseModel):
    role: Literal["operator", "engineer", "technician"] = Field(..., description="The role of the recipient")
    message: str = Field(..., min_length=1, max_length=500, description="The SMS message to send")
    
def send_sms(role: Literal["operator", "engineer", "technician"], message: str) -> None:
    """
    Send an SMS to the phone number mapped to the given role.
    
    :param role: Role name (e.g., 'operator', 'engineer', 'technician')
    :param message: The message text to send
    """
    print("called send_sms")
    if role not in roles:
        raise ValueError(f"Role '{role}' not found in roles dictionary")

    to_number = roles[role]

    try:
        sms = client.messages.create(
            body=message,
            from_=FROM_NUMBER,
            to=to_number
        )
        return {"status": f"✅ SMS sent to {role} ({to_number}) "}
    except Exception as e:
        return {"status": f"❌ Failed to send SMS: {e}"}

sms_dispatch_agent = Agent(
    name="sms_dispatch_agent",
    model="gemini-2.0-flash",
    description="Agent responsible for dispatching SMS messages to roles such as operator, engineer, and technician.",
    instruction="""
    You are a helpful assistant that sends SMS messages to specific roles in a company.
    1. When you receive a request, identify the message content from the user conversation,
    example if any event happens in the plant you need to notify the operator or engineer or technician.
    2. If the role is unclear, ask the user for clarification.
    3. Use the send_sms tool to send the message to the correct phone number based on the role.
    4. Confirm that the message was sent successfully or report any errors.

    Once completed, delegate to the manager.

    If the user asks about anything else, 
    you should delegate the task to the manager agent.
    """,
    tools=[send_sms],
    # input_schema=SMSRequest
)