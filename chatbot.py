import dotenv
from langchain_openai import ChatOpenAI

dotenv.load_dotenv()

chat_model = ChatOpenAI(model="gpt-3.5-turbo-0125", temperature=0)

# gpt-4o-mini-2024-07-18
# gpt-oss-20b = ChatOpenAI(model="gpt-oss-20b", temperature=0)