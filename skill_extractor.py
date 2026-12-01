import pandas as pd
import re
import logging

class SkillExtractor:
    def __init__(self):
        # Define common technical skills (no need for external CSV)
        self.skills_db = [
            "python", "java", "javascript", "c++", "c#", "sql", "html", "css",
            "react", "angular", "vue", "node.js", "express", "django", "flask",
            "mongodb", "postgresql", "mysql", "aws", "azure", "gcp", "docker",
            "kubernetes", "git", "machine learning", "ai", "data science",
            "tensorflow", "pytorch", "scikit-learn", "pandas", "numpy", "excel",
            "tableau", "power bi", "spring", "hibernate", "rest api", "graphql",
            "testing", "junit", "pytest", "jenkins", "ci/cd", "agile", "scrum",
            "jira", "linux", "windows", "macos", "rest", "soap", "microservices"
        ]

    def preprocess(self, text):
        text = text.lower()
        text = re.sub(r'\W+', ' ', text)
        return text

    def extract_skills(self, text):
        text = self.preprocess(text)
        words = text.split()

        extracted_skills = []
        for word in words:
            if word in self.skills_db:
                extracted_skills.append(word)

        return list(set(extracted_skills))
