
from typing import Literal
from pydantic import BaseModel, Field
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser, PydanticOutputParser
from langchain_core.runnables import RunnableBranch, RunnableLambda, RunnablePassthrough

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-3-flash-preview")

parser = StrOutputParser()


class Feedback(BaseModel):
    sentiment: Literal["positive", "negative"] = Field(
        ...,
        description="The sentiment of the feedback, either positive or negative."
    )


parser2 = PydanticOutputParser(pydantic_object=Feedback)


prompt1 = PromptTemplate(
    template="""Classify the following feedback as positive or negative.
Feedback: {text}

{format_instructions}""",
    input_variables=["text"],
    partial_variables={
        "format_instructions": parser2.get_format_instructions()
    }
)


prompt2 = PromptTemplate(
    template="Write a response to the positive feedback:\n{text}",
    input_variables=["text"]
)


prompt3 = PromptTemplate(
    template="Write a response to the negative feedback:\n{text}",
    input_variables=["text"]
)


classifier_chain = prompt1 | model | parser2


branch_chain = RunnableBranch(
    (
        lambda x: x["feedback"].sentiment == "positive",
        prompt2 | model | parser
    ),
    (
        lambda x: x["feedback"].sentiment == "negative",
        prompt3 | model | parser
    ),
    RunnableLambda(lambda x: "No valid sentiment found.")
)


chain = RunnablePassthrough.assign(
    feedback=classifier_chain
) | branch_chain


result = chain.invoke({
    "text": "I love the new features of your product!"
})

print(result)

chain.get_graph().print_ascii()
