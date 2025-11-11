import asyncio
from mcp_agent import RequestParams
from mcp_agent.core.fastagent import FastAgent

# Create the application
fast = FastAgent("proposals-agent")

# Define the agent
@fast.agent(
        name="default", 
        instruction="You are a helpful AI Agent",
        request_params=RequestParams(
            maxTokens=20000,
        ),
        servers=["git", "search", "time", "thinking", "filesystem", "fetch"])

async def main():
    # use the --model command line switch or agent arguments to change model
    async with fast.run() as agent:
        await agent.interactive()

if __name__ == "__main__":
    # asyncio.run(main())
    # INSERT_YOUR_CODE
    # Simple file writer: writes "Hello, workspace!" to workspace/hello.txt
    import os

    os.makedirs("workspace", exist_ok=True)
    with open("workspace/proposal/hello.txt", "w") as f:
        f.write("Hello, workspace 3!\n")
