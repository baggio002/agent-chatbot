import vertexai
import sys
sys.path.append('./localagent') 
from agent import root_agent

client = vertexai.Client(  # For service interactions via client.agent_engines
    project="zhaohu-test3",
    location="us-central1",
)

print(root_agent)

"""
remote_agent = client.agent_engines.create(
    agent=root_agent,
    config={
        "requirements": [
            "google-cloud-aiplatform[agent_engines,adk,langchain,ag2,llama_index]>=1.112.0",
            "google-adk",
            "google-cloud-bigquery"
        ],
        "staging_bucket": "gs://hu-agent-bucket",
        "display_name": "Super Hu Agent",
    },
)
"""
