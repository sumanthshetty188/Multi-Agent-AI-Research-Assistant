from agents.planner import PlannerAgent
from agents.researcher import ResearcherAgent
from agents.critic import CriticAgent
from agents.writer import WriterAgent
from config import TOP_K, MAX_ITERATIONS, MIN_SCORE

class Orchestrator:
    def __init__(self, llm, retriever):
        self.planner = PlannerAgent(llm)
        self.researcher = ResearcherAgent(llm, retriever)
        self.critic = CriticAgent(llm)
        self.writer = WriterAgent(llm)

    def run(self, question):
        trace = []
        plan = self.planner.plan(question)
        trace.append({"agent": "Planner", "detail": f"Created {len(plan)} sub-questions"})
        findings = [self.researcher.research(q, TOP_K) for q in plan]
        trace.append({"agent": "Researcher", "detail": f"Retrieved evidence for {len(findings)} sub-questions"})
        review = self.critic.review(findings)
        retries = 0
        while review["score"] < MIN_SCORE and review["weak"] and retries < MAX_ITERATIONS:
            retries += 1
            for idx in review["weak"]:
                findings[idx] = self.researcher.research(plan[idx], TOP_K * (retries + 1))
            review = self.critic.review(findings)
        trace.append({"agent": "Critic", "detail": f"Evidence presence score {review['score']:.0%}; retries {retries}"})
        report = self.writer.write(question, findings)
        trace.append({"agent": "Writer", "detail": "Generated report with source list"})
        return {"plan": plan, "findings": findings, "review": review, "report": report, "trace": trace}
