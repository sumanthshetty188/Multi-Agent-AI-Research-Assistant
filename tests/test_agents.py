from llm import MockLLM
from agents.planner import PlannerAgent
from agents.critic import CriticAgent

def test_planner():
    assert PlannerAgent(MockLLM()).plan("Explain RAG")

def test_critic():
    review = CriticAgent(MockLLM()).review([
        {"answer":"No source","sources":[]},
        {"answer":"Evidence","sources":[{"source":"a"}]}
    ])
    assert review["weak"] == [0]
    assert review["score"] == 0.5
