class PlannerAgent:
    def __init__(self, llm): self.llm = llm
    def plan(self, question):
        raw = self.llm.complete(
            "You are the Planner Agent. Break a research topic into 3 focused sub-questions.",
            f"QUESTION:\n{question}\nReturn one sub-question per line."
        )
        items = [x.strip(" -*0123456789.)\t") for x in raw.splitlines() if x.strip()]
        return items[:4] or [question]
