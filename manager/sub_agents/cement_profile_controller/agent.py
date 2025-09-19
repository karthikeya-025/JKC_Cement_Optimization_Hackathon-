from google.adk.agents import Agent
from google.adk.tools.tool_context import ToolContext
from pydantic import BaseModel, Field
from typing import Literal
from .mixer_dcs import controller


class ProfileName(BaseModel):
    profile_name: Literal["startup", "high_performance", "eco_mode"]
    
def apply_profile(profile_name: Literal["startup", "high_performance", "eco_mode"]) -> dict:
    """
    Apply a predefined profile to the cement plant controller.

    This function updates the controller's current input settings 
    based on the selected profile name. Each profile represents a 
    predefined configuration of key operational parameters such as 
    mill load, separator speed, and roller pressure.

    Parameters:
        profile_name (str): The name of the profile to apply. 
                            Must be one of the predefined profiles 
                            (e.g., 'startup', 'high_performance', 'eco_mode').

    Returns:
        dict: A status dictionary indicating success or failure of the operation.
              Example: {'status': "✅ Applied profile 'eco_mode'"}
    """
    print("called apply_profile")
    return controller.apply_profile(profile_name)


cement_profile_control_agent = Agent(
    name="cement_profile_control_agent",
    model="gemini-2.0-flash",
    description="Applies and adjusts predefined mixer profiles for the cement plant.",
    instruction=(
        """
        You are the head of cement plant mixer control of a cement manufacturing company.
        You control a cement plant mixer. You can apply one of the predefined profiles: 
        'startup', 'high_performance', or 'eco_mode'.
        1. You get orders from the manager to apply a specific profile.
        2. You use the apply_profile tool to set the mixer to the requested profile.
        3. You confirm the profile has been applied successfully. 

        Once the profile has been applied always delegate the task to the manager agent for the next steps.
        If the user asks about anything else, 
        you should delegate the task to the manager agent.
        """
    ),
    tools=[apply_profile],
    # input_schema=ProfileName
)