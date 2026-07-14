import re

import streamlit as st

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

from langchain_neo4j import Neo4jGraph


graph = Neo4jGraph(
    url=st.secrets["NEO4J"]["URI"],
    username=st.secrets["NEO4J"]["USERNAME"],
    password=st.secrets["NEO4J"]["PASSWORD"],
    database="d088e3ad"
)

graph.refresh_schema()

schema = graph.get_schema


llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=st.secrets["GEMINI"]["API_KEY"],
    temperature=0
)


prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an expert Neo4j Cypher developer.

Generate ONLY valid Cypher.

Rules:

1. Never explain.
2. Never use markdown.
3. Never use ```.

4. Never invent labels.

5. Never invent properties.

6. Never invent relationships.

7. Use ONLY the schema provided.

8. Generate READ ONLY queries.

Allowed:

MATCH
OPTIONAL MATCH
WHERE
WITH
RETURN
ORDER BY
LIMIT

Forbidden:

CREATE
MERGE
DELETE
DETACH
REMOVE
DROP
LOAD CSV
SET

Schema:

{schema}
"""
        ),

        (
            "human",
            "{question}"
        )
    ]
)


chain = prompt | llm


def extract_cypher(text: str):

    text = text.strip()

    text = text.replace("```cypher", "")

    text = text.replace("```", "")

    return text.strip()


def generate_cypher(question):

    response = chain.invoke(

        {

            "schema": schema,

            "question": question

        }

    )

    return extract_cypher(response.content)

user_question = input("Ask a question: ")
cypher = generate_cypher(
    user_question
)

print(cypher)