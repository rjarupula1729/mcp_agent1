
import asyncio

from dotenv import load_dotenv
from langchain_groq import ChatGroq

from mcp_use import MCPAgent, MCPClient

import os
from groq import Groq

async def run_memory_chat():
    """ Run a chat using MCPAgent's built-in conversation memroy."""

    load_dotenv()
    #client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
    os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

    config_file = "browser_mcp.json"

    print("Initializing chat....")

    client = MCPClient.from_config_file(config_file)
    llm = ChatGroq(model = "llama-3.1-8b-instant") #(model ="groq/compound") #

    agent = MCPAgent(
        llm =  llm, #"groq/compound",
        client = client,
        max_steps = 15,
        memory_enabled = True,
    )


    try:
        
        while True:

            user_input = input("\nYou:")

            if user_input.lower() in ['exit','quit']:
                print("Ending COnversation.....")
                break
            if user_input.lower() == "clear":
                agent.clear_conversation_history()
                print("Conversation history cleared.")
                continue
            print("\nAssistant: ", end="", flush=True)

            try:
                response = await agent.run(user_input)
                print(response)


            except Exception as e:
                print(f"\n Error: {e}")

    finally:
        if client and client.sessions:
            await client.close_all_sessions()

if __name__ == "__main__":
    asyncio.run(run_memory_chat())