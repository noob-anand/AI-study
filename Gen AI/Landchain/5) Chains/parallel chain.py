from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

load_dotenv()

prompt1=PromptTemplate(
    template='generate simple short notes on \n {text}',
    input_variables=['text']
)
prompt2=PromptTemplate(
    template='generate 5 simple questions on \n {text}',
    input_variables=['text']
)
prompt3=PromptTemplate(
    template='merge the provided notes and quizn \n notes {notes} \n quiz {quiz}',
    input_variables=['notes', 'quiz']
)

model = ChatGoogleGenerativeAI(model='gemini-3-flash-preview')

parser=  StrOutputParser()

parallel_chain = RunnableParallel({
    'notes': prompt1| model | parser,
    'quiz': prompt2 | model | parser
})

chain = parallel_chain | prompt3 | model | parser

result=chain.invoke({'text': 'Python programming'})

print(result)

chain.get_graph().print_ascii()