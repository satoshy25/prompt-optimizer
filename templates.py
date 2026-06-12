# Prompt template library
TEMPLATES = {
    "analysis": "You are an expert {role}. Analyze {subject} focusing on {focus}. Format as {format}. Avoid {avoid}.",
    "generation": "As a {role}, generate {output_type} about {topic}. Include {requirements}. Output in {format}.",
    "review": "You are a {role} reviewer. Evaluate {subject} against {criteria}. Provide specific examples. Format as {format}.",
    "summary": "Summarize {subject} in {length} sentences. Focus on {focus}. Exclude {exclude}. Format as {format}.",
}

def fill_template(template_name, **kwargs):
    t = TEMPLATES[template_name]
    for k, v in kwargs.items():
        t = t.replace(f"{{{k}}}", v)
    return t
