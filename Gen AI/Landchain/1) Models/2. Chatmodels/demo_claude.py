from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()

model = ChatAnthropic(model='claude-haiku-4-5-20251001', temperature=1.5)

result = model.invoke("Write a 5 line poem on cricket")

print(result.content)