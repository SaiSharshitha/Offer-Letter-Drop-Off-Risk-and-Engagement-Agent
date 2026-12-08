# Candidate Offer Letter Dropoff Risk Analysis and Retention Recommendation Agent

## 1. Project Overview

The Candidate Offer Letter Dropoff Risk Analysis and Retention Recommendation Agent is an AI-powered HR automation solution designed to help recruiters identify candidates who may be at risk of withdrawing after receiving an offer letter.

The system analyzes candidate engagement, communication patterns, response times, pre-onboarding meeting attendance, and compensation-related concerns to calculate a drop-off risk score.

Based on the analysis, the agent classifies candidates into Low, Medium, or High risk categories and generates actionable retention recommendations and personalized follow-up messages.

The solution combines n8n workflow automation, Google Gemini, Google Sheets, and a Streamlit dashboard to support candidate engagement monitoring and proactive HR decision-making.

## 2. Problem Statement

After receiving an offer letter, candidates may become less engaged due to competing job offers, compensation differences, delayed communication, or uncertainty about joining.

Recruiters may find it difficult to continuously monitor these signals across multiple candidates. As a result, potential drop-off risks may go unnoticed until the candidate withdraws or does not join.

This project addresses the problem by automating candidate engagement analysis, identifying potential drop-off risks, and recommending appropriate retention actions.

## 3. Project Objectives

- Monitor candidate engagement throughout the offer-to-joining process.
- Analyze email response times and communication patterns.
- Track pre-onboarding meeting attendance and counter-offer concerns.
- Consider offer compensation and competing offer differences.
- Calculate an overall candidate drop-off risk score.
- Classify candidates into Low, Medium, and High risk categories.
- Generate AI-assisted retention recommendations and follow-up messages.
- Provide recruiters with a dashboard to monitor candidate risk and engagement.
- Support proactive HR intervention through actionable insights.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| n8n | Workflow automation and orchestration |
| Google Gemini | Candidate communication analysis and retention recommendation generation |
| Google Sheets | Candidate record storage |
| Python | Dashboard development and data processing |
| Streamlit | Interactive candidate risk dashboard |
| Pandas | Data handling and processing |
| Plotly | Interactive charts and visualizations |
| gspread | Connecting the dashboard to Google Sheets |

## 5. System Architecture

The project follows a workflow-based architecture.

1. Recruiters submit candidate information through an n8n form.
2. n8n prepares the submitted candidate data.
3. A JavaScript code node calculates behavioural risk.
4. Google Gemini analyzes candidate communication and identifies positive and negative signals.
5. Behavioural risk and communication analysis are combined.
6. A JavaScript code node calculates the final drop-off risk score and classification.
7. Google Gemini generates retention recommendations, follow-up timelines, and candidate messages.
8. The final candidate record is stored in Google Sheets.
9. The Streamlit dashboard retrieves the stored records and displays candidate risk insights.

### Architecture Flow

Recruiter Form Submission  
↓  
n8n Candidate Data Preparation  
↓  
Behavioural Risk Calculation  
↓  
AI-Based Communication Analysis  
↓  
Combine Risk and Communication Analysis  
↓  
Final Drop-Off Risk Calculation  
↓  
AI-Based Retention Recommendations  
↓  
Google Sheets Storage  
↓  
Streamlit Dashboard

## 6. Main Features

### Candidate Engagement Monitoring
- Tracks average email response time.
- Monitors the candidate's last recorded response date.
- Tracks missed pre-onboarding meetings.
- Identifies counter-offer-related concerns.
- Considers offered and competing compensation.

### Behavioural Risk Analysis
- Calculates a behavioural risk score using candidate engagement indicators.
- Identifies important behavioural risk factors.
- Highlights potential compensation-related concerns.

### AI-Based Communication Analysis
- Analyzes candidate communication using Google Gemini.
- Identifies communication sentiment and engagement status.
- Extracts positive and negative communication signals.
- Generates a communication summary based on the available records.

### Final Drop-Off Risk Assessment
- Combines behavioural and communication risk scores.
- Calculates an overall drop-off risk score.
- Classifies candidates into Low, Medium, and High risk categories.

### Retention Recommendations
- Generates actionable HR retention recommendations.
- Suggests appropriate follow-up timelines.
- Drafts candidate follow-up messages.
- Identifies situations that may require HR escalation.

### Interactive Streamlit Dashboard
The dashboard includes six sections:

1. **Overview:** Displays candidate statistics, risk distribution, risk factors, and high-risk candidates.
2. **Candidate Records:** Displays candidate records with risk filters and search functionality.
3. **Retention Actions:** Shows recommended HR actions, follow-up timelines, and suggested candidate messages.
4. **Candidate Details:** Provides detailed information about an individual candidate, including risk scores and recommendations.
5. **Counter-Offer Simulation:** Provides an illustrative rule-based simulation using role demand and notice-period length.
6. **Manager Email Draft:** Generates editable manager email drafts based on the selected candidate's available information.

## 7. How the n8n Workflow Works

The workflow is named **Candidate Offer Letter Dropoff Risk Workflow**.

It contains the following main nodes:

| Node | Description |
|---|---|
| Candidate Details Form | Collects candidate details and offer-related information. |
| Prepare Candidate Data | Organizes the submitted candidate information. |
| Calculate Behavioural Risk | Calculates behavioural risk based on engagement indicators. |
| Analyze Candidate Communication | Uses Google Gemini to analyze communication sentiment and engagement. |
| Combine Risk and Communication Analysis | Combines behavioural and communication analysis. |
| Calculate Final Drop-Off Risk | Calculates the final risk score and assigns a risk category. |
| Generate Retention Recommendations | Generates retention actions, follow-up timelines, and candidate messages using Google Gemini. |
| Save Candidate Record to Google Sheets | Stores the final analysis and recommendations in Google Sheets. |

### Risk Calculation

The final risk score uses a weighted combination of behavioural risk and communication risk:

**Final Drop-Off Risk Score = (Behavioural Risk Score × 0.6) + (Communication Risk Score × 0.4)**

The resulting score is classified as:

- **Low Risk:** Score below 25
- **Medium Risk:** Score from 25 to below 50
- **High Risk:** Score of 50 or above

The communication risk score is based on the sentiment score generated during communication analysis.

## 8. How to Import and Run the n8n Workflow

### Prerequisites

- An n8n account or self-hosted n8n instance.
- A Google Gemini API credential.
- Google Sheets access.
- A Google spreadsheet with the required candidate record columns.

### Import Instructions

1. Log in to your n8n account.
2. Open the Workflows section.
3. Select the option to import a workflow from a file.
4. Select `candidate-dropoff-risk-workflow.json` from the `n8n-workflow` folder.
5. Open the imported workflow and review its nodes and connections.

### Configure Credentials

1. Configure your own Google Gemini API credentials for the Gemini Chat Model nodes.
2. Configure Google Sheets credentials.
3. Select your Google spreadsheet and the `Candidate Records` worksheet in the Google Sheets node.
4. Verify that the spreadsheet column mappings are correct.

### Execute the Workflow

1. Save the workflow.
2. Test the form using sample candidate information.
3. Execute the workflow and verify that all nodes complete successfully.
4. Check Google Sheets to confirm that the candidate record has been stored.
5. Publish or activate the workflow as required by your n8n version to accept production form submissions.

For more detailed instructions, refer to [`n8n-workflow/workflow-setup.md`](n8n-workflow/workflow-setup.md).

## 9. How to Run the Streamlit Dashboard

### Prerequisites

- Python 3.10 or a compatible Python version.
- Access to the project repository.
- Google Sheets API and Google Drive API enabled.
- A Google service account with access to the candidate spreadsheet.

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd candidate-dropoff-risk-dashboard
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with the actual repository URL.

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Configure Google Sheets Access

The dashboard requires Google Sheets credentials to retrieve candidate records.

Configure the following Streamlit secrets:

- `spreadsheet_id`
- `worksheet_name`
- `gcp_service_account`

The `gcp_service_account` section must contain the required service account credentials in the format expected by the application.

For local development, store these settings in:

`.streamlit/secrets.toml`

Do not upload this file or your service account JSON key to GitHub.

### Step 4: Run the Dashboard

```bash
streamlit run app.py
```

The dashboard will open in your browser.

## 10. Testing and Limitations

### Testing

The project was tested using sample candidate records representing different engagement patterns and risk scenarios.

Testing included:

- Submitting candidate information through the n8n form.
- Verifying behavioural risk calculations.
- Checking Google Gemini communication analysis.
- Validating final risk scores and risk classifications.
- Reviewing generated retention recommendations and candidate messages.
- Confirming that candidate records were successfully stored in Google Sheets.
- Verifying that the Streamlit dashboard retrieves and displays the stored records.
- Testing dashboard search, filters, candidate details, and interactive features.
- Checking the counter-offer simulation and editable manager email drafts.

### Failure-Safe Considerations

The workflow is designed to avoid making unsupported assumptions about candidate behaviour.

For example, when communication logs are incomplete, the analysis should rely only on the available information rather than inventing missing interactions or assuming that a candidate has rejected the offer.

When a communication sentiment score is unavailable, the final risk calculation uses a neutral fallback score of 50. Such cases should be reviewed by HR.

### Limitations

- The risk score is an indicative assessment and is not a validated prediction of candidate withdrawal.
- AI-generated communication analysis and recommendations depend on the quality and completeness of the submitted information.
- The counter-offer simulation is illustrative and rule-based, not a trained predictive model.
- Human HR review is required before taking retention or compensation-related decisions.
- The dashboard depends on the availability and access permissions of the connected Google Sheets spreadsheet.

## 11. Live Demo Links

- **Live n8n Form:** https://saisharshitha.app.n8n.cloud/form/e2aac2a4-8750-451a-9dd2-23c98296d27a
- **Live Streamlit Dashboard:** https://candidate-dropoff-risk-dashboard-arsn5xmmpag8ncf3egvfch.streamlit.app/
- **GitHub Repository:** https://github.com/SaiSharshitha/Offer-Letter-Drop-Off-Risk-and-Engagement-Agent
- **Demo Video:** [Add your YouTube demo video URL here]

## Screenshot of the workflow
<img width="1917" height="840" alt="Screenshot 2026-12-08 211048" src="https://github.com/user-attachments/assets/320d0a3a-914c-4eb7-bd2b-d48929a43767" />

---

## Project Note

This project is developed as a prototype to demonstrate how workflow automation and AI-assisted analysis can support candidate engagement monitoring and retention planning.

The system is intended to assist recruiters with identifying potential risks and making informed decisions. It does not replace human judgment or HR decision-making.
