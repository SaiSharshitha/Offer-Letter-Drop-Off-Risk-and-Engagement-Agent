# Workflow Setup Guide
## Candidate Offer Letter Dropoff Risk Workflow

### 1. Overview

The Candidate Offer Letter Dropoff Risk Workflow is an AI-powered n8n automation designed to help HR teams identify candidates who may be at risk of dropping out after receiving an offer letter.

The workflow collects candidate information through a form, evaluates behavioural and communication signals, calculates an overall drop-off risk level, and generates suitable retention recommendations.

The workflow classifies candidates into three risk levels:

- **Low:** The candidate shows positive engagement and fewer risk indicators.
- **Medium:** The candidate shows some signs of uncertainty or potential disengagement.
- **High:** The candidate shows multiple risk indicators and may require immediate HR attention.

### 2. Tools and Technologies

The workflow uses the following technologies:

- **n8n:** Workflow automation and orchestration.
- **Google Gemini:** AI-powered analysis of candidate communication and generation of retention recommendations.
- **Google Sheets:** Storage of candidate information, risk scores, communication analysis, and retention recommendations.
- **Streamlit:** Separate dashboard for viewing and monitoring candidate risk information.

### 3. Workflow Architecture

The workflow consists of the following nodes:

| Node | Purpose |
|---|---|
| Candidate Details Form | Collects candidate information through a form submission. |
| Prepare Candidate Data | Organizes and prepares the submitted candidate details. |
| Calculate Behavioural Risk | Calculates behavioural risk using factors such as response time, missed meetings, counter-offer concerns, and compensation differences. |
| Analyze Candidate Communication | Uses Google Gemini to analyze communication sentiment, engagement, and positive or negative signals. |
| Combine Risk and Communication Analysis | Combines behavioural risk information with communication analysis. |
| Calculate Final Drop-Off Risk | Calculates the final risk score and classifies the candidate as Low, Medium, or High risk. |
| Generate Retention Recommendations | Uses Google Gemini to generate recommended HR actions, follow-up timelines, and candidate communication messages. |
| Save Candidate Record to Google Sheets | Stores the final candidate analysis and recommendations in Google Sheets. |

### 4. Prerequisites

Before setting up the workflow, ensure that you have:

1. An n8n account or self-hosted n8n instance.
2. Access to Google Gemini and a valid API credential.
3. A Google account.
4. A Google Sheets spreadsheet prepared with the required candidate record columns.

### 5. Importing the Workflow

1. Log in to your n8n account.
2. Open the Workflows section.
3. Select the option to import a workflow from a file.
4. Choose `candidate-offerletter-dropoff-risk-workflow.json` from the `n8n-workflow` folder in this repository.
5. Open the imported workflow and verify that all nodes and connections are available.

**Important:** The exported workflow may contain references to credentials from the original n8n account. You must configure your own credentials after importing it.

### 6. Configuring Credentials and Services

#### Google Gemini

1. Create or access a Google Gemini API credential.
2. Open the Google Gemini Chat Model nodes.
3. Select your Gemini credential.
4. Verify that the model configuration is available.

#### Google Sheets

1. Create or select a Google Sheets spreadsheet.
2. Prepare a worksheet named `Candidate Records`.
3. Ensure that the worksheet contains the required column headers for candidate details, risk analysis, communication analysis, and retention recommendations.
4. Configure Google Sheets credentials in n8n.
5. Open the **Save Candidate Record to Google Sheets** node.
6. Select your spreadsheet and the `Candidate Records` worksheet.
7. Verify that the column mappings match the spreadsheet headers.

### 7. Running the Workflow

1. Open the imported workflow in n8n.
2. Verify that the form trigger and all connected nodes are configured correctly.
3. Save the workflow.
4. Test the workflow using the form's test mode.
5. Submit sample candidate information.
6. Verify that the workflow executes successfully.
7. Check the Google Sheets worksheet to confirm that the candidate record has been added.

After successful testing, publish or activate the workflow as required by your n8n version.

Use the production form URL to submit new candidate records when the workflow is active.

### 8. Expected Output

For every candidate submission, the workflow generates and stores:

- Candidate details and offer information.
- Behavioural risk score and risk level.
- Communication sentiment and engagement status.
- Positive and negative communication signals.
- Communication summary.
- Communication risk score.
- Final drop-off risk score and risk level.
- Retention priority.
- Recommended HR actions and their rationale.
- Suggested candidate follow-up message.
- Follow-up timeline.
- Escalation requirement and reason.

The resulting records are stored in Google Sheets and used by the Streamlit dashboard for monitoring and review.

### 9. Testing and Validation

The workflow can be tested using sample candidate records with different engagement patterns.

Suggested test scenarios include:

- **Low-risk scenario:** Candidate responds promptly, attends pre-onboarding meetings, and confirms interest in joining.
- **Medium-risk scenario:** Candidate shows some uncertainty, raises compensation concerns, or has occasional communication gaps.
- **High-risk scenario:** Candidate has delayed responses, misses pre-onboarding meetings, and has competing offer or compensation concerns.

After each test, verify the generated risk score, risk classification, communication analysis, retention recommendations, and Google Sheets record.

The generated recommendations should be reviewed by HR before any action is taken.

### 10. Important Notes

- The workflow is a prototype designed to support HR decision-making.
- Risk scores are indicative and should not be treated as guaranteed predictions of candidate behaviour.
- Google Gemini generates communication analysis and retention recommendations based on the available candidate information.
- The workflow should not assume candidate intentions or invent events that are not present in the submitted information.
- Missing or incomplete information should be treated carefully and reviewed by HR.
- Compensation decisions and final retention actions should remain under authorized HR review.
- Configure your own API credentials and Google Sheets access before running the workflow.
- Never upload API keys, private credentials, access tokens, or service account JSON keys to a public repository.

### 11. Related Project Components

The complete project includes:

- **n8n workflow:** Automates candidate risk analysis and retention recommendations.
- **Google Sheets:** Stores candidate records and generated results.
- **Streamlit dashboard:** Displays candidate risk levels, risk factors, retention actions, candidate details, counter-offer simulation, and manager email drafts.

Refer to the main `README.md` file for the complete project overview and instructions for running the dashboard.
