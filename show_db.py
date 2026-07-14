from neo4j import GraphDatabase
import streamlit as st

driver = GraphDatabase.driver(
    st.secrets["NEO4J"]["URI"],
    auth=(
        st.secrets["NEO4J"]["USERNAME"],
        st.secrets["NEO4J"]["PASSWORD"]
    )
)

with driver.session() as session:
    print(session.run("RETURN db.nameFromElementId(elementId(())) AS db").single())