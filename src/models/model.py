from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
# from langchain_aws import ChatBedrock
#from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings  

load_dotenv()

### chat model
llm_model =ChatOpenAI(
    model="gpt-4-turbo-2024-04-09",
    temperature=0,
)
# llm_model =  ChatBedrock(model_id="anthropic.claude-sonnet-4-20250514-v1:0", region_name="us-west-2", temperature=0)   
#llm_model = ChatGoogleGenerativeAI(
# model="gemini-2.0-flash",                   
 #  temperature=0,                                
#)

### embedding model
embed_model =  OpenAIEmbeddings(
    model="text-embedding-3-small"   # or text-embedding-3-large, up to you
)