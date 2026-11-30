import asyncio
import os

from dotenv import load_dotenv
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient

load_dotenv()  # loads OPENAI_API_KEY from the .env file


async def main():
    # Read the API key from the environment, never hard-code it
    model_client = OpenAIChatCompletionClient(
        model="gpt-4o-mini",
        api_key=os.environ["OPENAI_API_KEY"],
    )

    agent = AssistantAgent(
        name="hr_assistant",
        model_client=model_client,
        system_message="You are an HR assistant.",
    )

    # Say exactly what "5 lines" means so the model doesn't guess
    task = (
        "Write a job description for a Junior Python Developer. "
        "Start with the job title on its own line, then give exactly 5 numbered "
        "bullet points, one short sentence each. No intro, no closing text."
    )

    try:
        await Console(agent.run_stream(task=task))
    finally:
        await model_client.close()  # an unclosed client leaves the script hanging


if __name__ == "__main__":
    asyncio.run(main())