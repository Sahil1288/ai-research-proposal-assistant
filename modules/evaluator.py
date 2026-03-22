def evaluate_proposal(llm, proposal):

    prompt = f"""
You are a Senior Research Grant Proposal Evaluator.

TASK:
Evaluate the following research proposal on 4 criteria.

IMPORTANT RULES:
1. The proposal may have MORE sections than the standard structure — this is ACCEPTABLE and should NOT be penalized.
2. Only penalize if a CORE section is completely missing.
3. Core sections are: Introduction, Problem Statement, Objectives, Methodology, Conclusion, References.
4. Extra sections like "Preliminary Literature Review", "Budget Justification", "Expected Outcomes" are BONUS sections — do NOT penalize for their presence or order.
5. Do NOT hallucinate missing sections — only mark a section missing if it is truly absent from the text.
6. Judge order only based on core sections, ignore extra sections when checking order.

SCORING RULES:
- Perfect structure → 9–10
- Minor issue → 7–8
- Multiple issues → 4–6
- Major issues → <4

Return EXACTLY in this format:

**Clarity:** X/10
**Reason:** <your explanation>

**Structure:** X/10
**Reason:** <your explanation>

**Relevance:** X/10
**Reason:** <your explanation>

**Scientific Depth:** X/10
**Reason:** <your explanation>

Suggestions:
1. ...
2. ...
3. ...

Proposal:
{proposal}
"""

    response = llm.invoke(prompt)
    output = response.content
    output = output.replace("**Reason:**", "\n**Reason:**")

    return output