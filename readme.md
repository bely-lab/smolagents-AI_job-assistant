## Smolagents AI Job Assistant

A simple AI project using the **Smolagents** framework for CV screening and job application support.

## Overview

This project shows how an AI agent can use a custom Python tool to analyze a candidate CV against job requirements.

The assistant checks:

- matched skills
- missing skills
- education section
- projects
- experience

## Implementation

The system uses:

- **One Smolagents agent**
- **One custom CV Analyzer tool**
- **Hugging Face model API**

The agent first runs the tool, then creates a short recruiter-style summary.

## Input

- Candidate CV text  
- Job keywords

## Output

- Matched skills  
- Missing skills  
- CV completeness check  
- Strengths  
- Improvement suggestions
