# 🛡️ ClaimSure – AI-Powered Insurance Claim Triage Agent

An intelligent insurance claim processing system built using **Python, LangGraph, NVIDIA Nemotron, and Streamlit**. ClaimSure automates insurance claim evaluation, calculates eligible payouts, identifies high-risk claims, and generates AI-powered explanations for claim decisions.

🔗 **Live Demo:** [ClaimSure Insurance Agent](https://claimsure-insurance-agent-3mbs9l3y2bdclwelpqpmra.streamlit.app/)

---

## 📌 Project Overview

Processing insurance claims manually can be time-consuming and error-prone. ClaimSure addresses this challenge by combining rule-based decision-making with an AI-powered workflow.

The system evaluates claim information and policy details, applies predefined business rules, calculates eligible payouts, and generates clear explanations using NVIDIA Nemotron.

It also uses LangGraph to organize the claim-processing workflow into multiple sequential nodes.

## ✨ Key Features

- **Automated Claim Processing:** Evaluates insurance claims using predefined business rules.
- **LangGraph Workflow:** Implements a multi-step AI agent workflow.
- **AI-Powered Explanations:** Uses NVIDIA Nemotron to explain claim decisions.
- **Payout Calculation:** Calculates eligible payouts based on deductibles and coverage limits.
- **Risk Detection:** Identifies claims that require manual investigation.
- **Review Ticket Generation:** Creates tickets for claims requiring manual review.
- **Decision Logging:** Records claim-processing decisions.
- **Interactive Dashboard:** Displays claim statistics, charts, and processing results.
- **Data Explorer:** Allows users to explore and filter claim records.
- **Claim History:** Provides access to processed claim information.

## 🏗️ System Architecture

```text
             Insurance Claim
                    |
                    ▼
             Load Claim Data
                    |
                    ▼
             Load Policy Data
                    |
                    ▼
             Apply Decision Rules
                    |
                    ▼
             Calculate Payout
                    |
                    ▼
          Manual Review / Ticket
                    |
                    ▼
          NVIDIA Nemotron AI
                    |
                    ▼
             Decision Logging
                    |
                    ▼
             Final Claim Result
                    |
                    ▼
           Streamlit Dashboard
```

## 🔄 LangGraph Workflow

The project uses seven sequential LangGraph nodes:

| Node | Responsibility |
|---|---|
| 1. Get Claim | Retrieves claim information |
| 2. Get Policy | Retrieves associated policy details |
| 3. Decision | Applies insurance business rules |
| 4. Payout | Calculates eligible payout |
| 5. Review | Creates manual review tickets |
| 6. Explanation | Generates AI-powered explanations |
| 7. Logging | Records claim decisions |

## 📋 Business Rules

ClaimSure uses the following decision rules:

| Condition | Decision |
|---|---|
| Policy is not Active | REJECT |
| Required documents are missing | REQUEST_DOCUMENTS |
| Claim amount exceeds ₹2,00,000 | ESCALATE_MANUAL_REVIEW |
| Previous claims in 12 months are 4 or more | ESCALATE_MANUAL_REVIEW |
| Policy age is less than 30 days | ESCALATE_MANUAL_REVIEW |
| None of the above conditions apply | APPROVE |

### 💰 Payout Calculation

The eligible payout is calculated using:

```python
payout = max(
    0,
    min(
        amount_claimed - deductible,
        coverage_limit
    )
)
```

This ensures that the payout does not exceed the policy coverage limit and never becomes negative.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data processing |
| NumPy | Numerical operations |
| LangGraph | AI agent workflow |
| LangChain | LLM integration |
| NVIDIA Nemotron | AI-powered explanations |
| OpenAI SDK | NVIDIA API integration |
| Streamlit | Interactive web application |
| Pydantic | Data validation |
| Matplotlib | Data visualization |
| Git & GitHub | Version control and project hosting |
| Streamlit Cloud | Application deployment |

## 📂 Project Structure

```text
ClaimSure-Insurance-Agent/
│
├── data/
│   ├── claims.csv
│   └── policies.csv
│
├── src/
│   ├── app.py
│   ├── agent.py
│   ├── graph_agent.py
│   ├── data_tools.py
│   ├── decision_rules.py
│   ├── payout.py
│   ├── review_tools.py
│   ├── logging_tools.py
│   └── llm_tools.py
│
├── docs/
│
├── outputs/
│
├── logs/
│
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/shakshimalvi/ClaimSure-Insurance-Agent.git
```

### 2. Navigate to the Project

```bash
cd ClaimSure-Insurance-Agent
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure NVIDIA API Key

Create a `.env` file in the project root:

```env
NVIDIA_API_KEY=your_nvidia_api_key
```

Get an API key from [NVIDIA Build](https://build.nvidia.com/).

**Important:** Never upload your `.env` file or API key to GitHub.

### 6. Run the Streamlit Application

```bash
streamlit run src/app.py
```

The application will open in your browser.

## 📊 Dataset Information

The project uses two CSV datasets:

**1. Claims Dataset (`claims.csv`)**
- Total records: 40
- Contains claim IDs, policy IDs, claim types, claimed amounts, document status, and descriptions.

**2. Policies Dataset (`policies.csv`)**
- Total records: 30
- Contains policy IDs, customer details, insurance plans, coverage limits, deductibles, policy status, and claim history.

## 📈 Project Results

<img width="1678" height="586" alt="Screenshot 2026-12-01 193232" src="https://github.com/user-attachments/assets/860d0f68-0dcf-437e-9729-cdc744b14f95" />
<img width="1885" height="775" alt="Screenshot 2026-12-01 193216" src="https://github.com/user-attachments/assets/618fcb98-1b76-4804-b5c4-50faa367d289" />
<img width="1869" height="359" alt="Screenshot 2026-12-01 193158" src="https://github.com/user-attachments/assets/f8c07892-8ce5-4e96-be52-8656aebb776e" />
<img width="1897" height="747" alt="Screenshot 2026-12-01 193151" src="https://github.com/user-attachments/assets/217f3834-5374-48b5-9d0d-d3fe4ba3a12c" />


The original rule-based batch processing run evaluated 40 claims.

| Decision | Number of Claims |
|---|---:|
| Approved | 16 |
| Rejected | 7 |
| Manual Review | 12 |
| Documents Required | 5 |
| **Total** | **40** |

## 🚀 Deployment

The application is deployed using Streamlit Community Cloud.

🔗 **Live Application:**  
https://claimsure-insurance-agent-3mbs9l3y2bdclwelpqpmra.streamlit.app/

## 🔮 Future Enhancements

- Add authentication and role-based access.
- Integrate document upload and automated verification.
- Add advanced fraud detection using machine learning.
- Introduce database integration for persistent claim records.
- Add detailed claim analytics and reporting.
- Implement human approval workflows for escalated claims.

## 👩‍💻 Author

**Shakshi Malvi**

B.Tech Computer Science & Engineering Student

- GitHub: [@shakshimalvi](https://github.com/shakshimalvi)
- LinkedIn: [Shakshi Malvi](https://www.linkedin.com/in/shakshi-malvi/)
- Portfolio: [Personal Portfolio](https://shakshimalvi.github.io/)

---

⭐ If you find this project interesting, feel free to explore the repository and the live application!

*Built as an AI-powered insurance claim automation project using Python, LangGraph, and NVIDIA Nemotron.*
