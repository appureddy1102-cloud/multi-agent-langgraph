\# Multi-Agent AI Workflow with LangGraph



\## Project Overview

This project demonstrates a multi-agent AI workflow using LangGraph and Python.



Four specialised AI agents work together to research a topic and generate a final reviewed report.



\## Agents



1\. \*\*Planner Agent\*\* – Creates a research plan.

2\. \*\*Researcher Agent\*\* – Collects information using an LLM.

3\. \*\*Writer Agent\*\* – Generates a structured report.

4\. \*\*Reviewer Agent\*\* – Reviews and improves the report.



\## Workflow



User Question → Planner → Researcher → Writer → Reviewer → Final Report



\## Technologies Used

\- Python

\- LangGraph

\- LangChain

\- Groq LLM

\- python-dotenv



\## Project Structure



```text

multi-agent-langgraph/

├── agents/

│   ├── \_\_init\_\_.py

│   ├── llm.py

│   ├── planner.py

│   ├── researcher.py

│   ├── writer.py

│   └── reviewer.py

├── graph/

│   ├── \_\_init\_\_.py

│   └── workflow.py

├── app.py

├── .env

└── .gitignore

```



\## Installation



Clone the repository:



```bash

git clone https://github.com/appureddy1102-cloud/multi-agent-langgraph.git

cd multi-agent-langgraph

```



Install dependencies:



```bash

pip install -r requirements.txt

```



Configure your Groq API key in a `.env` file:



```text

GROQ\_API\_KEY=your\_groq\_api\_key

```



Never share or upload your API key.



\## Run the Project



```bash

python app.py

```



Enter a research question and the agents will process it to generate a final report.



\## Author

Appu Reddy



\## GitHub Repository

https://github.com/appureddy1102-cloud/multi-agent-langgraph

