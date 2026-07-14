import pandas as pd
import streamlit as st

from neo4j import GraphDatabase


# ----------------------------
# CONNECT
# ----------------------------

driver = GraphDatabase.driver(
    st.secrets["NEO4J"]["URI"],
    auth=(
        st.secrets["NEO4J"]["USERNAME"],
        st.secrets["NEO4J"]["PASSWORD"]
    )
)


# ----------------------------
# QUERY
# ----------------------------

def run(query, params=None):

    with driver.session() as session:

        session.run(query, params or {})


# ----------------------------
# CLEAR DATABASE
# ----------------------------

print("Clearing database...")

run("""
MATCH (n)
DETACH DELETE n
""")


# ----------------------------
# CONSTRAINTS
# ----------------------------

constraints = [

"""
CREATE CONSTRAINT employee_id IF NOT EXISTS
FOR (e:Employee)
REQUIRE e.employee_id IS UNIQUE
""",

"""
CREATE CONSTRAINT project_name IF NOT EXISTS
FOR (p:Project)
REQUIRE p.name IS UNIQUE
""",

"""
CREATE CONSTRAINT skill_name IF NOT EXISTS
FOR (s:Skill)
REQUIRE s.name IS UNIQUE
""",

"""
CREATE CONSTRAINT tech_name IF NOT EXISTS
FOR (t:Technology)
REQUIRE t.name IS UNIQUE
""",

"""
CREATE CONSTRAINT dept_name IF NOT EXISTS
FOR (d:Department)
REQUIRE d.name IS UNIQUE
"""

]

for q in constraints:
    run(q)

print("Constraints created")


# ----------------------------
# LOAD CSV
# ----------------------------

employees = pd.read_csv("data/employees.csv")

departments = pd.read_csv("data/departments.csv")

projects = pd.read_csv("data/projects.csv")

skills = pd.read_csv("data/skills.csv")

technologies = pd.read_csv("data/technologies.csv")

employee_skills = pd.read_csv("data/employee_skills.csv")

employee_projects = pd.read_csv("data/employee_projects.csv")

employee_managers = pd.read_csv("data/employee_managers.csv")

project_technologies = pd.read_csv("data/project_technologies.csv")

project_departments = pd.read_csv("data/project_departments.csv")


# ----------------------------
# EMPLOYEES
# ----------------------------

print("Importing Employees...")

for _, row in employees.iterrows():

    run("""

MERGE (e:Employee {employee_id:$id})

SET

e.name=$name,

e.email=$email,

e.designation=$designation,

e.department=$department,

e.experience=$experience

""",

{

"id":int(row.employee_id),

"name":row["name"],

"email":row["email"],

"designation":row["designation"],

"department":row["department"],

"experience":int(row["experience"])

}

)

# ----------------------------
# DEPARTMENTS
# ----------------------------

print("Departments...")

for _, row in departments.iterrows():

    run("""

MERGE (:Department {name:$name})

""",

{

"name":row.department

}

)

# ----------------------------
# PROJECTS
# ----------------------------

print("Projects...")

for _, row in projects.iterrows():

    run("""

MERGE (p:Project {name:$name})

SET

p.project_id=$id,

p.status=$status

""",

{

"id":int(row.project_id),

"name":row.project,

"status":row.status

}

)

# ----------------------------
# SKILLS
# ----------------------------

print("Skills...")

for _, row in skills.iterrows():

    run("""

MERGE (:Skill {name:$name})

""",

{

"name":row.skill

}

)

# ----------------------------
# TECHNOLOGIES
# ----------------------------

print("Technologies...")

for _, row in technologies.iterrows():

    run("""

MERGE (:Technology {name:$name})

""",

{

"name":row.technology

}

)

# ----------------------------
# EMPLOYEE -> SKILL
# ----------------------------

print("Employee Skills...")

for _, row in employee_skills.iterrows():

    run("""

MATCH (e:Employee {employee_id:$emp})

MATCH (s:Skill {name:$skill})

MERGE (e)-[:HAS_SKILL]->(s)

""",

{

"emp":int(row.employee_id),

"skill":row.skill

}

)

# ----------------------------
# EMPLOYEE -> PROJECT
# ----------------------------

print("Employee Projects...")

for _, row in employee_projects.iterrows():

    run("""

MATCH (e:Employee {employee_id:$emp})

MATCH (p:Project {name:$project})

MERGE (e)-[:WORKS_ON]->(p)

""",

{

"emp":int(row.employee_id),

"project":row.project

}

)

# ----------------------------
# PROJECT -> TECHNOLOGY
# ----------------------------

print("Project Technologies...")

for _, row in project_technologies.iterrows():

    run("""

MATCH (p:Project {name:$project})

MATCH (t:Technology {name:$technology})

MERGE (p)-[:USES]->(t)

""",

{

"project":row.project,

"technology":row.technology

}

)

# ----------------------------
# PROJECT -> DEPARTMENT
# ----------------------------

print("Project Departments...")

for _, row in project_departments.iterrows():

    run("""

MATCH (p:Project {name:$project})

MATCH (d:Department {name:$department})

MERGE (p)-[:BELONGS_TO]->(d)

""",

{

"project":row.project,

"department":row.department

}

)

# ----------------------------
# REPORTS TO
# ----------------------------

print("Managers...")

for _, row in employee_managers.iterrows():

    run("""

MATCH (e:Employee {employee_id:$emp})

MATCH (m:Employee {employee_id:$mgr})

MERGE (e)-[:REPORTS_TO]->(m)

""",

{

"emp":int(row.employee_id),

"mgr":int(row.manager_id)

}

)

driver.close()

print()

print("=================================")

print(" Neo4j Import Successful ")

print("=================================")