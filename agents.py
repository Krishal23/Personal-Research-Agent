from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools import web_search, scrape_url

load_dotenv()

llm = ChatMistralAI(model= "mistral-small-2506", temperature = 0)
parser = StrOutputParser()


def build_search_agent():
    return create_agent(
        model = llm,
        tools = [web_search]
    )

def build_reader_agent():
    return create_agent(
        model=llm,
        tools= [scrape_url]
    )

#writer chain
writer_prompt = ChatPromptTemplate.from_messages([
    ("system","You are an expert research writer. Write clear, strucured and insightful reports."),
    ("human","""
        Write a detailed Research Report on the topic below:
        Topic: {topic}
        Research Gathered: 
        {research}

        Structure the Report as:
        - Introduction
        - Key Findings (minimum 3 well-explained points)
        - Conclusion
        - Sources (list of all urls find and used for research)

        Be detailed, factual and professional.
    """)
])

writer_chain = writer_prompt | llm | parser

#critic_chain
critic_prompt = ChatPromptTemplate.from_messages([
    ("system","You are a sharp and constructive research critic. Be honest and specific."),
    ("human","""
        Review the research report below and evaluate it strictly.
        Report: {report}
        
        Respond in this exact format:

        Score: X/10

        Strengths:
        - ...
        - ...

        Areas to improve:
        - ...
        - ...

        One line verdict:
        - ...
    """)
])
critic_chain= critic_prompt | llm | parser
