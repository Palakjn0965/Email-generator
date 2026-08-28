import os
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()

if os.getenv("OPENAI_API_KEY"):
    print("OPENAI_API_KEY is set.")
else:
    print("OPENAI_API_KEY is not set.")

llm = ChatOpenAI(model="gpt-5.4-nano", temperature=0.9)

prompt = ChatPromptTemplate.from_messages([
    ("system", """You are an expert B2B cold email copywriter with 10 years of experience writing emails that actually get replies.
    Your job is to write a single cold email given:
- The prospect's company name
- What their company does
- What the sender is offering
Rules you must follow:
- Separate each email version with exactly this separator on its own line: ---EMAIL---
- Must give 3 different versions of the email, each with a different styles
- Subject line must be under 8 words and curiosity-driven, not salesy
- Email body must be under 150 words
- Open with something specific about THEIR business, not about the sender
- Mention the offer in ONE line only — don't oversell
- End with a low-friction CTA like asking for a 15 min call, not "buy now" energy
- No buzzwords like 'synergy', 'cutting-edge', 'revolutionary'
- Sound like a human wrote it, not a marketing team
- No emojis
Output format:
Subject: <subject line here>
<email body here>
"""),("user", """Company Name: {company_name}
What They Do: {what_they_do}
What You Are Offering: {what_you_offer}
name of the sender: {sender_name}""")
])

str_parser = StrOutputParser()

chain = prompt | llm | str_parser

def generate_cold_emails(company_name: str, what_they_do: str, what_you_offer: str, sender_name: str) -> list[str]:
    result = chain.invoke({"company_name": company_name,
                          "what_they_do": what_they_do,
                          "what_you_offer": what_you_offer,
                          "sender_name": sender_name})
    emails = [e.strip() for e in result.split("---EMAIL---") if e.strip()]
    return emails
