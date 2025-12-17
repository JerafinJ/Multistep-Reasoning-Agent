import streamlit as st
import ollama
import sympy as sp
import re

# ----------------------------
# LLM Call
# ----------------------------
def call_llm(prompt, model="phi"):
    response = ollama.chat(
        model=model,
        messages=[{"role": "user", "content": prompt}],
    )
    return response["message"]["content"]


# ----------------------------
# Math Solver Tool
# ----------------------------
def solve_math(expression):
    try:
        result = sp.sympify(expression)
        return str(result)
    except Exception as e:
        return f"Error solving expression: {e}"


# ----------------------------
# Agent
# ----------------------------
def math_agent(problem):
    reasoning_prompt = f"""
You are a mathematical problem-solving agent.

Steps:
1. Understand the word problem
2. Convert it into a mathematical expression
3. Solve it
4. Verify the answer

Problem:
{problem}

Return your response in this format:

Reasoning:
...

Math Expression:
...

Final Answer:
...
"""

    llm_output = call_llm(reasoning_prompt)

    # Extract math expression if present
    expression_match = re.search(r"Math Expression:\s*(.*)", llm_output)

    if expression_match:
        expression = expression_match.group(1)
        solution = solve_math(expression)
    else:
        solution = "Could not extract expression."

    return llm_output, solution


# ----------------------------
# Streamlit UI
# ----------------------------
st.set_page_config(page_title="Math Word Problem Agent", layout="centered")

st.title("🧮 LLM Math Word Problem Solver")
st.caption("Powered by Ollama + Streamlit")

problem = st.text_area("Enter a math word problem:", height=150)

if st.button("Solve"):
    with st.spinner("Thinking..."):
        llm_response, tool_solution = math_agent(problem)

    st.subheader("🤖 Agent Reasoning")
    st.markdown(llm_response)

    st.subheader("🧠 Tool-Based Verification")
    st.code(tool_solution)
    
