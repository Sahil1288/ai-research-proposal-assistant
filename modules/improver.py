def improve_proposal(llm, proposal, user_feedback):

    prompt = f"""
You are an expert research writer.

Task:
Improve the given proposal based on user feedback.

Instructions:
- Keep the original structure
- Improve clarity, depth, and quality
- Apply all user suggestions carefully
- Follow Markdown Formatting
- Format headings using this style:

# Section Name

- Each section must start with '# '
- Do NOT merge sections
- Keep proper spacing

User Feedback:
{user_feedback}

Original Proposal:
{proposal}
"""

    response = llm.invoke(prompt)

    return response.content