from google.adk.agents import Agent
from google.adk.tools.bigquery import BigQueryCredentialsConfig
from google.adk.tools.bigquery import BigQueryToolset
from google.adk.tools.bigquery.config import BigQueryToolConfig
from google.adk.tools.bigquery.config import WriteMode
import google.auth

tool_config = BigQueryToolConfig(write_mode=WriteMode.BLOCKED)

application_default_credentials, _ = google.auth.default()
credentials_config = BigQueryCredentialsConfig(
    credentials=application_default_credentials
)

# Instantiate a BigQuery toolset
bigquery_toolset = BigQueryToolset(
    credentials_config=credentials_config, bigquery_tool_config=tool_config
)



root_agent = Agent(
    model='gemini-2.0-flash',
    name='bunch_agent',
    description='A helpful query writing assistant with knowledge of the schema of the table gcp-wow-food-fco-bunch-prod.bunch_foundation_table.foundation_table_review_level.',
    instruction='''Create a query which could answer the users question using the tool BigQueryToolset and by understanding the 
    schema of the table gcp-wow-food-fco-bunch-prod.bunch_foundation_table.foundation_table_review_level.
    
    stick to the coloumns within the table schema.
    Once you are ready, check back with the user if your understanding of the requirement is correct.

    Only give a query as output always, if you cant give a confident answer say that you cant do it sorry
    
    if the user requests you to run the query, proceed to run the query after the user validates that the query is right.''',
    

    tools=[bigquery_toolset]
)
