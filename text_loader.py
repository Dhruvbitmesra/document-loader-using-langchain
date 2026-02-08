from langchain_community.document_loaders import TextLoader
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

model=ChatOpenAI()

prompt=PromptTemplate(
    template="write the summary about {poem}",
    input_variables=['poem']
)

parser=StrOutputParser()

loader=TextLoader()

 
docs=loader.load()

print(type(docs))

docs[0].page_content

docs[0].metadata

chain=prompt|model|parser

print(chain.invoke({'poem':docs[0].page_content}))

