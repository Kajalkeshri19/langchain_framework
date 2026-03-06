from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain_openai import OpenAI
from config.settings import OPENAI_API_KEY

def create_chain():
    prompt = PromptTemplate(
        input_variables=["question"],
        template="You are a helpful assistant. Answer the following question:\n{question}"
    )
    llm = OpenAI(openai_api_key=OPENAI_API_KEY)
    return LLMChain(prompt=prompt, llm=llm)