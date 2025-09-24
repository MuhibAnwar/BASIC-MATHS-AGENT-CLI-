from agents import Agent, Runner, function_tool
from agents import agent, tool
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


# Step 1: Define a tool (calculator)
from agents import Agent, Runner, function_tool

# Define a tool
@function_tool
def add_numbers(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b

# Create the agent with the tool
my_agent = Agent(
    name="MyMathAgent",
    instructions="You are a helpful math assistant. Use your tools when needed.Greet with I am MathGPT",
    tools=[add_numbers]
)

# Run the agent (synchronously)
result = Runner.run_sync(my_agent, "What is 7 + 13?")
print("Final output:", result.final_output)
# Run the agent (asynchronously)
# result = await Runner.run_async(my_agent, "What is 8 + 13?")