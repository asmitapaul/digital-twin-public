# AI Twin — A Custom LLM Agent with Tool Calling:

An LLM-powered AI Twin that interacts with users through a **conversational interface**, handles queries using **custom tools**, and sends **real-time mobile notifications** when it encounters unknown questions or collects user email addresses.

**Live Link:** https://asmitas-digital-ai-twin.onrender.com/

## Project Summary:

This project implements a **Digital Twin** using a custom-built LLM agent architecture. Rather than using an agent framework such as LangChain or CrewAI, the agent's tool-calling mechanism has been **implemented manually using LLM API calls, JSON tool definitions, and a Python execution loop**.

The agent can use an individual's Linkedin Profile, Resume or professional summary as context and answer user queries.

**Web Interface and Deployment:** Built the conversational interface using Gradio and deployed the application on Render.

The AI Twin can respond to user queries conversationally, identify questions it cannot adequately answer and record them for future review, collect email addresses from interested users interested to get in touch and send real-time mobile notifications whenever either of these events occur.

## Screenshots:

### Chat Landing Page:
![Chat Landing Page](Digital_Twin_Project/Digital_Twin_Landing_Page_Screenshot.png)

### Agent uses LinkedIn/Resume as context to answer queries:
![Chat Screenshot 1](Digital_Twin_Project/Digital_Twin_Chat_Screenshot1.png)

### Email ID provided by user recorded using custom tools:
![Chat Screenshot 2](Digital_Twin_Project/Digital_Twin_Chat_Screenshot2.png)

### Real-time notifications received using Pushover:
![Pushover Screenshot 1](Digital_Twin_Project/Digital_Twin_Pushover_Screenshot1.jpg)

### Tool called to record user interest via Pushover:
![Pushover Screenshot 2](Digital_Twin_Project/Digital_Twin_Pushover_Screenshot2.jpg)

