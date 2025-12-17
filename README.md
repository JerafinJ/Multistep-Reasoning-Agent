# LLM-Based Math Word Problem Solver

## Overview

This project is a lightweight LLM-powered agent that solves mathematical word problems using local language models via Ollama and a Streamlit web interface.
It is designed to run entirely offline, making it suitable for low-resource systems and environments without cloud APIs.

The agent understands natural-language math problems, converts them into mathematical expressions, solves them using symbolic computation, and presents clear reasoning and final answers.

## Features

🔹 Natural language math word problem solving

🔹 Runs 100% locally (no API keys required)

🔹 Optimized for low RAM systems (2–4 GB)

🔹 Step-by-step reasoning + final answer

🔹 Tool-assisted verification using SymPy

🔹 Simple and interactive Streamlit UI

## Tech Stack

Python

Ollama (local LLM inference)

Streamlit (web interface)

SymPy (symbolic math solving)

## Example Usage

Input

If a train travels 60 km in 1.5 hours, what is its speed?


Output

Step-by-step reasoning

Mathematical expression: 60 / 1.5

Final answer: 40 km/h

## How It Works

User enters a word problem

LLM interprets the problem and generates a math expression

SymPy solves the expression

Agent verifies and presents the final answer

Streamlit displays reasoning and result 

## Future Improvements

 Multi-step agent reasoning loop

 Visual math explanations

 Automatic answer verification

 Geometry and graph support

 Streaming responses

## Author
JERAFIN J
