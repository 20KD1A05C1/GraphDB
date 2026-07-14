import os
import random
import pandas as pd
from faker import Faker

fake = Faker("en_IN")

random.seed(42)
Faker.seed(42)

os.makedirs("data", exist_ok=True)

# -----------------------------
# CONFIG
# -----------------------------

NUM_EMPLOYEES = 100

# -----------------------------
# MASTER DATA
# -----------------------------

departments = [
    "AI",
    "Cloud",
    "Banking",
    "Healthcare",
    "DevOps"
]

designations = [
    "Software Engineer",
    "Senior Software Engineer",
    "Tech Lead",
    "Cloud Engineer",
    "Data Engineer",
    "ML Engineer",
    "DevOps Engineer",
    "Solution Architect"
]

skills = [
    "Python",
    "Java",
    "C#",
    "SQL",
    "Neo4j",
    "AWS",
    "Azure",
    "Docker",
    "Kubernetes",
    "LangChain",
    "RAG",
    "React",
    "Angular",
    "Spring Boot",
    "FastAPI",
    "Flask",
    "Machine Learning",
    "TensorFlow",
    "PyTorch",
    "Kafka",
    "Redis",
    "MongoDB",
    "PostgreSQL",
    "Git",
    "Linux",
    "Terraform",
    "Power BI",
    "Spark",
    "Snowflake",
    "NodeJS"
]

technologies = [
    "Neo4j",
    "Kafka",
    "Redis",
    "Docker",
    "Kubernetes",
    "AWS",
    "Azure",
    "LangChain",
    "Gemini API",
    "FastAPI",
    "Flask",
    "Spring Boot",
    "Angular",
    "React",
    "MongoDB",
    "PostgreSQL",
    "Terraform",
    "Spark",
    "Snowflake",
    "ElasticSearch"
]

projects = [
    ("Knowledge Graph", "AI"),
    ("Enterprise Chatbot", "AI"),
    ("Cloud Migration", "Cloud"),
    ("Kubernetes Upgrade", "Cloud"),
    ("Payment Gateway", "Banking"),
    ("Fraud Detection", "Banking"),
    ("Patient Portal", "Healthcare"),
    ("Medical Analytics", "Healthcare"),
    ("CI/CD Automation", "DevOps"),
    ("Monitoring Platform", "DevOps"),
    ("GraphRAG", "AI"),
    ("Customer 360", "Banking"),
    ("Data Lake", "Cloud"),
    ("Loan Processing", "Banking"),
    ("Inventory System", "Cloud"),
    ("HR Portal", "Cloud"),
    ("Recommendation Engine", "AI"),
    ("Retail Analytics", "AI"),
    ("Claims Processing", "Healthcare"),
    ("Log Analytics", "DevOps")
]


employees = []

for emp_id in range(1, NUM_EMPLOYEES + 1):

    dept = random.choice(departments)

    employees.append({
        "employee_id": emp_id,
        "name": fake.name(),
        "email": f"user{emp_id}@company.com",
        "designation": random.choice(designations),
        "department": dept,
        "experience": random.randint(1,15)
    })

employees_df = pd.DataFrame(employees)


department_df = pd.DataFrame({
    "department": departments
})



skill_df = pd.DataFrame({
    "skill": skills
})



technology_df = pd.DataFrame({
    "technology": technologies
})


project_rows = []

for idx, project in enumerate(projects,1):

    project_rows.append({
        "project_id": idx,
        "project": project[0],
        "department": project[1],
        "status": random.choice([
            "Active",
            "Completed",
            "Planning"
        ])
    })

projects_df = pd.DataFrame(project_rows)



department_skills = {

    "AI":[
        "Python",
        "Neo4j",
        "LangChain",
        "RAG",
        "Machine Learning",
        "TensorFlow",
        "PyTorch",
        "Docker"
    ],

    "Cloud":[
        "AWS",
        "Azure",
        "Docker",
        "Kubernetes",
        "Terraform",
        "Linux"
    ],

    "Banking":[
        "Java",
        "Spring Boot",
        "SQL",
        "Kafka",
        "PostgreSQL"
    ],

    "Healthcare":[
        "Python",
        "SQL",
        "MongoDB",
        "FastAPI",
        "Flask"
    ],

    "DevOps":[
        "Docker",
        "Kubernetes",
        "Terraform",
        "Linux",
        "AWS",
        "Git"
    ]
}


employee_skills = []

for emp in employees:

    chosen = random.sample(
        department_skills[emp["department"]],
        random.randint(3,5)
    )

    for skill in chosen:

        employee_skills.append({
            "employee_id": emp["employee_id"],
            "skill": skill
        })

employee_skill_df = pd.DataFrame(employee_skills)


employee_projects = []

for emp in employees:

    dept_projects = [
        p[0]
        for p in projects
        if p[1]==emp["department"]
    ]

    assigned = random.sample(
        dept_projects,
        min(2,len(dept_projects))
    )

    for project in assigned:

        employee_projects.append({
            "employee_id": emp["employee_id"],
            "project": project
        })

employee_project_df = pd.DataFrame(employee_projects)


project_tech = []

for project,dept in projects:

    techs = random.sample(
        technologies,
        random.randint(3,6)
    )

    for tech in techs:

        project_tech.append({
            "project": project,
            "technology": tech
        })

project_tech_df = pd.DataFrame(project_tech)


project_department_df = pd.DataFrame([
    {
        "project":p,
        "department":d
    }
    for p,d in projects
])

manager_ids = list(range(1,11))

employee_manager = []

for emp in employees:

    if emp["employee_id"] in manager_ids:
        continue

    employee_manager.append({
        "employee_id":emp["employee_id"],
        "manager_id":random.choice(manager_ids)
    })

employee_manager_df = pd.DataFrame(employee_manager)


employees_df.to_csv("data/employees.csv",index=False)

department_df.to_csv("data/departments.csv",index=False)

skill_df.to_csv("data/skills.csv",index=False)

technology_df.to_csv("data/technologies.csv",index=False)

projects_df.to_csv("data/projects.csv",index=False)

employee_skill_df.to_csv(
    "data/employee_skills.csv",
    index=False
)

employee_project_df.to_csv(
    "data/employee_projects.csv",
    index=False
)

employee_manager_df.to_csv(
    "data/employee_managers.csv",
    index=False
)

project_tech_df.to_csv(
    "data/project_technologies.csv",
    index=False
)

project_department_df.to_csv(
    "data/project_departments.csv",
    index=False
)

print("Dataset generated successfully.")