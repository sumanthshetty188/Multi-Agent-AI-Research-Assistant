"""Optional Claude LLM and an offline mock for demonstrations."""
import re

class MockLLM:
    def complete(self, system, prompt):
        role = system.lower()
        if "planner" in role:
            q = prompt.split("QUESTION:", 1)[-1].strip()
            return "\n".join([
                f"What are the main concepts of {q}?",
                f"What evidence, applications, or examples relate to {q}?",
                f"What limitations or challenges relate to {q}?"
            ])
        if "researcher" in role:
            evidence = prompt.split("EVIDENCE:", 1)[-1].split("QUESTION:", 1)[0].strip()
            if not evidence:
                return "Insufficient evidence found in the uploaded documents."
            # Keep retrieved chunk labels so the reader can trace evidence.
            parts = [line.strip() for line in evidence.splitlines() if line.strip()]
            return " ".join(parts[:8])
        if "critic" in role:
            return "Review completed. Source presence and evidence coverage were checked."
        return prompt

class ClaudeLLM:
    def __init__(self, api_key, model):
        import anthropic
        self.client = anthropic.Anthropic(api_key=api_key)
        self.model = model

    def complete(self, system, prompt):
        message = self.client.messages.create(
            model=self.model, max_tokens=1800, system=system,
            messages=[{"role": "user", "content": prompt}]
        )
        return "".join(b.text for b in message.content if getattr(b, "type", "") == "text")

def get_llm(force_mock=False):
    from config import ANTHROPIC_API_KEY, CLAUDE_MODEL
    if not force_mock and ANTHROPIC_API_KEY:
        return ClaudeLLM(ANTHROPIC_API_KEY, CLAUDE_MODEL)
    return MockLLM()
