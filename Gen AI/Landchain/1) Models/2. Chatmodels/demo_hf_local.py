from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline


llm= HuggingFacePipeline.from_model_id(
    model_id='AlexWortega/tini_llama_fullo',
    task='text-generation'
)

model=ChatHuggingFace(llm=llm)

result = model.invoke('What is the capital of India')

print(result.content)