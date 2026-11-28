\# Multi-Agent AI Workflow with LangGraph



\## Project Overview



This project demonstrates a multi-agent AI workflow built using Python, LangGraph, LangChain and Groq LLM.



Four specialised AI agents collaborate to process a research question and generate a structured, reviewed report.



\## Agents



1\. \*\*Planner Agent\*\* – Creates a research plan.

2\. \*\*Researcher Agent\*\* – Generates research findings using an LLM.

3\. \*\*Writer Agent\*\* – Creates a structured research report.

4\. \*\*Reviewer Agent\*\* – Reviews and improves the generated report.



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

├── requirements.txt

├── README.md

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



Create a `.env` file in the project directory and add your Groq API key:



```text

GROQ\_API\_KEY=your\_groq\_api\_key

```



Never share or upload your API key.



\## Run the Project



```bash

python app.py

```



Enter a research question and the four agents will process it to generate a final report.



\## Important Note



The generated report is AI-produced. Its factual claims and statistics should be independently verified before use.



\## Author



Appu Reddy



\## GitHub Repository



https://github.com/appureddy1102-cloud/multi-agent-langgraph

