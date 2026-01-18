# Marketing Insights Analyzer

## Overview
Marketing teams receive large volumes of unstructured customer feedback from reviews, surveys, social media, and support tickets.  
This project converts raw customer feedback into **structured, actionable marketing insights** using two approaches:

1. **Azure OpenAI (LLM-based analysis)**
2. **Rule-based baseline analysis**

Both approaches are evaluated and compared on **speed, cost, accuracy, and consistency**.

---

## Project Structure
```
marketing-insights-analyzer/
│
├── data/
│ └── feedback_samples.csv
│
├── baseline/
│ └── rule_based.py
│
├── azure_openai/
│ └── llm_analyzer.py
│
├── evaluation/
│ └── compare.py
│
├── utils/
│ └── preprocess.py
│
├── main.py
├── requirements.txt
└── README.md

```
---

## Input
Unstructured customer feedback such as:
- App reviews
- Survey responses
- Customer support messages

Example:
"The app is great but the subscription is too expensive"


---

## Output Format
Both systems return insights in the same structured format:

```json
{
  "sentiment": "Negative",
  "themes": ["Pricing"],
  "complaints": ["Subscription is too expensive"],
  "improvement_suggestions": ["Introduce flexible pricing plans"]
}
```
## Phase 1: Azure OpenAI–Based Analyzer

### Approach
Uses Azure OpenAI with structured prompting to extract marketing insights.

### Capabilities
- Context-aware sentiment analysis  
- Key theme extraction  
- Detailed complaint identification  
- Actionable improvement suggestions  

### Advantages
- High accuracy and semantic understanding  
- Handles nuanced language and mixed sentiment  
- Produces human-like recommendations  

### Limitations
- Higher latency per request  
- API usage cost  
- Slight response variability  

---

## Phase 2: Rule-Based Baseline Analyzer

### Approach
Uses deterministic keyword matching and rule-based classification.

### Capabilities
- Keyword-based sentiment detection  
- Theme classification  
- Static improvement suggestions  

### Advantages
- Extremely fast execution  
- Zero API cost  
- Fully deterministic and consistent  

### Limitations
- Limited contextual understanding  
- Struggles with implicit or mixed sentiment  
- Hard to scale for diverse language patterns  

---

## Phase 3: Comparison

| Metric         | Rule-Based | Azure OpenAI |
|---------------|-----------|--------------|
| Speed         | Very Fast | Moderate     |
| Cost          | Free      | API-based    |
| Accuracy      | Medium    | High         |
| Consistency   | Very High | Medium       |
| Insight Depth | Low       | High         |

---

## Sample Execution Output

```json
{
  "baseline_time": 0.0,
  "llm_time": 4.11,
  "baseline_output": {
    "sentiment": "Neutral",
    "themes": ["Pricing"],
    "complaints": ["Issue related to Pricing"],
    "improvement_suggestions": ["Introduce flexible pricing plans"]
  },
  "llm_output": {
    "sentiment": "Mixed",
    "themes": ["Subscription", "Pricing"],
    "complaints": ["Subscription is too expensive"],
    "improvement_suggestions": ["Offer affordable subscription plans"]
  }
}
