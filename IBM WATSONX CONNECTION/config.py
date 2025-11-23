"""
Configuration file for IBM Watson Orchestrate Agent Connection
"""
import os

# Watson Orchestrate Agent Configuration
AGENT_NAME = "shadow_mentor"
API_URL = "https://api.eu-gb.watson-orchestrate.cloud.ibm.com/instances/3bc8278c-7cdd-48bd-b803-270980ed236c"
API_KEY = "IKeVV624aQIlJiq-68eHz9kG9tHKt_VUfGSPtgXnwSGj"

# API Endpoints
# Note: Agent ID can be discovered automatically or set manually
# If your agent name is "shadow_mentor", you may need to set the actual agent ID here
AGENT_ID = "c61998ed-c191-4ad1-9797-e9e29138d62f"  # Set this to your actual agent ID if known, e.g., "ApiKey-c48bc4df-2373-4bba-800b-7b610808d41d"
SESSION_ENDPOINT = f"{API_URL}/v2/agents"
MESSAGE_ENDPOINT = f"{API_URL}/v2/agents"

# Request Settings
REQUEST_TIMEOUT = 30
MAX_RETRIES = 3
RETRY_DELAY = 1

# Response Settings
DEFAULT_RESPONSE_FORMAT = "json"

