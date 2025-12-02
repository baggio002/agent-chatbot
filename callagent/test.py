import vertexai
import asyncio

client = vertexai.Client(  # For service interactions via client.agent_engines
    project="zhaohu-test3",
    location="us-central1",
)

adk_app = client.agent_engines.get(name="projects/zhaohu-test3/locations/us-central1/reasoningEngines/4112820000719372288")

# print(adk_app)
async def create_session_by_user_id(user_id: str):
    session = await adk_app.async_create_session(user_id="zhaohu")
    print('###############')
    print(session)

# asyncio.run(create_session_by_user_id('zhaohu'))

async def list_session(user_id: str):
    print('==================')
    response = await adk_app.async_list_sessions(user_id=user_id)
    print('execute list session')
    try:
        for session in response.sessions:
            print('########')
            print(session)
    except Exception:
        print('no session')

# asyncio.run(list_session('zhaohu'))

async def query():
    async for event in adk_app.async_stream_query(
        user_id="zhaohu",
        message="give me info about a customer. name: wayfair, shard: Data",
    ):
        print(event)

asyncio.run(query())
