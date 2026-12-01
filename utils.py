import re

def extract_experience(text):
    matches = re.findall(r'(\d+)\s+years?', text.lower())
    if matches:
        return max(matches)
    return "Not Found"

def extract_education(text):
    education_keywords = ["bachelor", "master", "phd", "b.tech", "m.tech"]
    found = [edu for edu in education_keywords if edu in text.lower()]
    return found if found else ["Not Found"]
