import streamlit as st

from langchain_community.graphs import Neo4jGraph


graph = Neo4jGraph(
    url=st.secrets["NEO4J"]["URI"],
    username=st.secrets["NEO4J"]["USERNAME"],
    password=st.secrets["NEO4J"]["PASSWORD"],
    database="d088e3ad"
)

schema = graph.schema

print(schema)