import os
from dotenv import load_dotenv

from google.adk.agents import LlmAgent
from google.adk.tools.mcp_tool.mcp_toolset import MCPToolset, \
                StdioServerParameters, StdioConnectionParams
from google.adk.models import Gemini
from google.genai.types import HttpRetryOptions

load_dotenv()
google_maps_api_key = os.environ.get("GOOGLE_MAPS_API_KEY")

if not google_maps_api_key:
    print("WARNING: GOOGLE_MAPS_API_KEY is not set. Please set it as an environment variable or update it in the script.")

retry_options = HttpRetryOptions(initial_delay=1, attempts=6)

root_agent = LlmAgent(
    model=Gemini(model=os.getenv("MODEL"), retry_options=retry_options),
    name='maps_assistant_agent',
    instruction="""
        Help the user with mapping, directions, and finding places
        using Google Maps tools.
    """,

    ## Add the MCPToolset below:
    tools=[
      MCPToolset(
      connection_params=StdioConnectionParams(
          server_params=StdioServerParameters(
              command='npx',
              args=[
                  "-y",
                  "@modelcontextprotocol/server-google-maps",
              ],
              env={
                  "GOOGLE_MAPS_API_KEY": google_maps_api_key
              }
          ),
          timeout=15,
          ),
      )
  ],
)
