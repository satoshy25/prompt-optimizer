# prompt-optimizer — Improve your LLM prompts
import re

class PromptOptimizer:
    RULES = {
        "has_context":    {"weight": 2, "check": lambda p: len(p) > 50},
        "has_examples":   {"weight": 3, "check": lambda p: bool(re.search(r"(example|for instance|e.g.|such as)", p.lower()))},
        "has_format":     {"weight": 2, "check": lambda p: bool(re.search(r"(format|output as|list|json|markdown)", p.lower()))},
        "has_constraints":{"weight": 2, "check": lambda p: bool(re.search(r"(must|should|only|never|avoid|limit)", p.lower()))},
        "has_role":       {"weight": 1, "check": lambda p: bool(re.search(r"(you are|act as|role|persona|expert)", p.lower()))},
        "no_vague":       {"weight": 2, "check": lambda p: not bool(re.search(r"(something|anything|whatever)", p.lower()))},
    }

    def score(self, prompt):
        total, passed, missed = 0, [], []
        for rule, cfg in self.RULES.items():
            if cfg["check"](prompt): total += cfg["weight"]; passed.append(rule)
            else: missed.append(rule)
        max_s = sum(c["weight"] for c in self.RULES.values())
        return {"score": total, "max": max_s, "pct": round(total/max_s*100,1), "missed": missed}

    def optimize(self, prompt):
        r = self.score(prompt)
        tips = {"has_examples":"Add example output","has_format":"Specify output format","has_constraints":"Add constraints",
                "has_role":"Define AI role","has_context":"Add context","no_vague":"Be specific"}
        suggestions = [tips[m] for m in r["missed"] if m in tips]
        return {"score": r, "suggestions": suggestions}

if __name__ == "__main__":
    po = PromptOptimizer()
    print("Weak prompt:", po.score("Tell me about AI"))
    print("Strong prompt:", po.score("You are an expert. Explain AI in 3 bullets. Format as markdown. Avoid jargon."))
