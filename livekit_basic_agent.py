from dotenv import load_dotenv
from livekit import agents
from livekit.agents import Agent, AgentSession, RunContext
from livekit.agents.llm import function_tool
import livekit.plugins.openai as openai
import livekit.plugins.deepgram as deepgram
import livekit.plugins.silero as silero
from datetime import datetime
import os

load_dotenv(".env")


class Assistant(Agent):
    """Basic voice AI assistant"""
    def __init__(self):
        super().__init__(
            instructions="""You are a helpful and friendly voice AI assistant.
            Keep your responses concise and natural, as if having a conversation.
            """
            )
        
async def entrypoint(ctx: agents.JobContext):
    """Entry point for the agent"""

    # Configure the voice pipeline with the essentials
    session = AgentSession(
        llm=openai.realtime.RealtimeModel(
            voice="coral"
        )
    )

    # Start the session
    await session.start(
        room=ctx.room,
        agent=Assistant()
    )

    # Generate initial greeting
    await session.generate_reply(
        instructions="Greet the user and offer your assistance."
    )


if __name__ == "__main__":
    agents.cli.run_app(agents.WorkerOptions(entrypoint_fnc=entrypoint))
