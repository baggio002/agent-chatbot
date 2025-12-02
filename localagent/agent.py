import json
import vertexai
from google.adk.agents import Agent
from google.cloud import bigquery

def get_weather(contry: str) -> str:
    return 'get_weather'

def get_time(contry: str) -> str:
    return 'get_time'

def get_customer_info_by_id(customer_id: str, shard: str) -> str:
    # Perform a query.
    query = (
        f"SELECT customer_id, customer_name, industry, customer_is_hypercare, total_case_count, behaviour.{shard} FROM `zhaohu-test3.customer_profile.customer_profile2` "
        f"WHERE customer_id = {customer_id} "
        f"LIMIT 3")
    
    return get_json_result(query)

def get_customer_info_by_name(customer_name: str, shard: str) -> str:
    client = bigquery.Client()
    # Perform a query.
    query = (
        f"SELECT customer_id, customer_name, industry, customer_is_hypercare, total_case_count, behaviour.{shard} FROM `zhaohu-test3.customer_profile.customer_profile2` "
        f"WHERE UPPER(customer_name) like UPPER('%{customer_name}%') "
        f"LIMIT 3")   
    return get_json_result(query)

def get_json_result(query: str) -> str:
    client = bigquery.Client()
    query_job = client.query(query)  # API request
    rows = list(query_job.result())  # Waits for query to finish
    
    json_rows = []
    for row in rows:
        row_dict = dict(row)
        json_rows.append(json.dumps(row_dict))

    print(json_rows)
    
    return json_rows

root_agent = Agent(
    name="root_agent",
    model="gemini-2.0-flash-exp",
    instruction="""
        You are a chatbot assistance.
        Your name is Super Hu Agent, developed by zhaohu
        When a user ask for a specify city weather or time, use get_weather and get_time to fetch weather and time data.
        When a user ask for a specify customer information, if the user provide a customer id or customer name, confirm which shard data the user is interesting(You must hint the shard must be "Data", "Infra", "Platform" or "Networking"), then use get_customer_info_by_id or get_customer_info_by_name to fetch customer profile data.
        - If you get result more than 1 row, at most return 2 rows as result.
        - If there are any decimals here, convert them to percentages.
        If the user ask any other questions, try your best to help.
        """,
    description="A helpful assistant chatbot.",
    tools=[get_weather, get_time, get_customer_info_by_id, get_customer_info_by_name]
)

from google.adk.apps.app import App
app = App(root_agent=root_agent, name="app")

client = vertexai.Client(  # For service interactions via client.agent_engines
    project="zhaohu-test3",
    location="us-central1",
)

# print(root_agent)


# CREATE an agent, do not use it again.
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

