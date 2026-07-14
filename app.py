import re
import streamlit as st

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_neo4j import Neo4jGraph


# ============================================================
# CONNECT TO NEO4J
# ============================================================

graph = Neo4jGraph(
    url=st.secrets["NEO4J"]["URI"],
    username=st.secrets["NEO4J"]["USERNAME"],
    password=st.secrets["NEO4J"]["PASSWORD"],
    database="d088e3ad"
)

graph.refresh_schema()

schema = graph.get_schema


# ============================================================
# GEMINI
# ============================================================

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=st.secrets["GEMINI"]["API_KEY"],
    temperature=0
)


# ============================================================
# CYPHER GENERATION PROMPT
# ============================================================

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an expert Neo4j Cypher developer.

Generate ONLY valid Cypher.

Never explain.

Never use markdown.

Never use ```.

Use ONLY the schema.

Never invent labels.

Never invent properties.

Never invent relationships.

Generate READ ONLY queries.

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
SET
LOAD CSV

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


# ============================================================
# HELPERS
# ============================================================

FORBIDDEN = [
    "CREATE",
    "DELETE",
    "DETACH",
    "MERGE",
    "SET",
    "DROP",
    "REMOVE",
    "LOAD CSV"
]


def extract_cypher(text: str):
    text = text.replace("```cypher", "")
    text = text.replace("```", "")
    return text.strip()


def validate_query(query: str):

    q = query.upper()

    for keyword in FORBIDDEN:
        if keyword in q:
            return False

    return True


# ============================================================
# GENERATE CYPHER
# ============================================================

def generate_cypher(question):

    response = chain.invoke(
        {
            "schema": schema,
            "question": question
        }
    )

    cypher = extract_cypher(response.content)

    return cypher


# ============================================================
# EXECUTE CYPHER
# ============================================================

def execute_cypher(cypher):

    if not validate_query(cypher):
        raise Exception("Unsafe Cypher Query")

    return graph.query(cypher)


# ============================================================
# FINAL ASK FUNCTION
# ============================================================

def ask(question):

    cypher = generate_cypher(question)

    records = execute_cypher(cypher)

    return {
        "cypher": cypher,
        "records": records
    }


# ============================================================
# TEST
# ============================================================

if __name__ == "__main__":

    question = input("Ask a question: ")

    result = ask(question)

    print("\nGenerated Cypher:\n")
    print(result["cypher"])

    print("\nDatabase Results:\n")

    if len(result["records"]) == 0:
        print("No records found")
    else:
        for row in result["records"]:
            print(row)