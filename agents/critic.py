class CriticAgent:
    def __init__(self, llm): self.llm = llm
    def review(self, findings):
        weak = [i for i, item in enumerate(findings)
                if not item.get("sources") or "Insufficient evidence" in item.get("answer", "")]
        score = (len(findings) - len(weak)) / max(len(findings), 1)
        feedback = self.llm.complete(
            "You are the Critic Agent. Review evidence coverage and identify unsupported claims.",
            str(findings)
        )
        return {"score": score, "weak": weak, "feedback": feedback}
