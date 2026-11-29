class WriterAgent:
    def __init__(self, llm): self.llm = llm
    def write(self, question, findings):
        body = [f"# Research Report: {question}", "",
                "## Executive Summary",
                "This report summarizes information retrieved from the documents supplied by the user.", ""]
        for i, item in enumerate(findings, 1):
            body += [f"## {i}. {item['question']}", item["answer"], "", "**Evidence sources:**"]
            if item["sources"]:
                for src in item["sources"]:
                    body.append(f"- [{src['number']}] {src['source']}, chunk {src['chunk_id']} (retrieval score {src['score']:.3f})")
            else:
                body.append("- No supporting source retrieved.")
            body.append("")
        body += ["## Conclusion",
                 "The report is limited to the evidence retrieved from the uploaded documents. Review the cited source passages before relying on the findings."]
        return "\n".join(body)
