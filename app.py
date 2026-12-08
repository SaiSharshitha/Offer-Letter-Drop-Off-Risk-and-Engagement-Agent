import ast
import re
from collections import Counter

import gspread
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Candidate Drop-Off Risk Dashboard", page_icon="📊", layout="wide")

st.markdown("""
<style>
.main {background:#f7f9fc;}
[data-testid="stMetric"] {background:white;border:1px solid #e5eaf1;padding:14px;border-radius:12px;}
</style>
""", unsafe_allow_html=True)

st.title("Candidate Drop-Off Risk Dashboard")
st.caption("AI-powered candidate engagement, flight-risk monitoring and retention insights")


@st.cache_data(ttl=60)
def load_records():
    credentials = dict(st.secrets["gcp_service_account"])
    sheet_id = st.secrets["spreadsheet_id"]
    tab_name = st.secrets.get("worksheet_name", "Candidate Records")
    client = gspread.service_account_from_dict(credentials)
    worksheet = client.open_by_key(sheet_id).worksheet(tab_name)
    return pd.DataFrame(worksheet.get_all_records())


def norm(value):
    return re.sub(r"[^a-z0-9]+", "_", str(value).strip().lower()).strip("_")


def find_col(df, *names):
    for name in names:
        key = norm(name)
        if key in df.columns:
            return df[key]
    return pd.Series([""] * len(df), index=df.index)


def list_cell(value):
    if value is None or (isinstance(value, float) and pd.isna(value)):
        return []
    if isinstance(value, list):
        return [str(x).strip() for x in value if str(x).strip()]
    text = str(value).strip()
    if not text or text.lower() in {"nan", "none", "[]"}:
        return []
    try:
        parsed = ast.literal_eval(text)
        if isinstance(parsed, (list, tuple)):
            return [str(x).strip() for x in parsed if str(x).strip()]
    except (ValueError, SyntaxError):
        pass
    return [x.strip(" -•'\"") for x in re.split(r"[\n;]+", text) if x.strip(" -•'\"")]


try:
    raw = load_records()
    if raw.empty:
        st.warning("No candidate records were found in the Candidate Records worksheet.")
        st.stop()

    raw.columns = [norm(c) for c in raw.columns]
    df = pd.DataFrame(index=raw.index)
    df["candidate_name"] = find_col(raw, "Candidate_Name", "Candidate Name")
    df["email"] = find_col(raw, "Email", "Candidate_Email")
    df["role"] = find_col(raw, "Role")
    df["risk_score"] = pd.to_numeric(find_col(raw, "Final_Drop_Off_Risk_Score", "Flight_Risk_Score"), errors="coerce")
    df["risk_level"] = find_col(raw, "Risk_Level", "Final_Drop_Off_Risk_Level").astype(str).str.strip().str.title()
    df["sentiment"] = find_col(raw, "Communication_Sentiment")
    df["engagement"] = find_col(raw, "Engagement_Status")
    df["priority"] = find_col(raw, "Retention_Priority")
    df["actions"] = find_col(raw, "Recommended_Actions", "Retention_Action")
    df["negative_signals"] = find_col(raw, "Negative_Signals", "Risk_Factors")
    df["summary"] = find_col(raw, "Communication_Summary")
    df["message"] = find_col(raw, "Candidate_Message")
    df["timeline"] = find_col(raw, "Follow_Up_Timeline")
    df["escalation"] = find_col(raw, "Escalation_Required").astype(str).str.strip().str.lower().isin(["true", "yes", "1"])
    df["escalation_reason"] = find_col(raw, "Escalation_Reason")
    df["actions_list"] = df["actions"].apply(list_cell)
    df["signals_list"] = df["negative_signals"].apply(list_cell)

except Exception as exc:
    st.error("Unable to connect to the Google Sheet.")
    st.write("Check the Streamlit secrets, spreadsheet ID, worksheet name, and sharing permission.")
    st.code(str(exc))
    st.stop()



st.sidebar.header("Filters")
risk_levels = st.sidebar.multiselect("Risk level", ["Low", "Medium", "High"], default=["Low", "Medium", "High"])
search = st.sidebar.text_input("Search candidate or role")

# Search across all candidate records first
search_matches = df.copy()

if search.strip():
    search_matches = search_matches[
        search_matches["candidate_name"].astype(str).str.contains(search.strip(), case=False, na=False)
        | search_matches["role"].astype(str).str.contains(search.strip(), case=False, na=False)
    ]

    if search_matches.empty:
        st.warning(
            f"No candidate or role matching '{search}' was found. "
            "Please check the spelling or try another search."
        )

# Apply the selected risk-level filter
view = search_matches[
    search_matches["risk_level"].isin(risk_levels)
].copy()

total = len(df)
low = int((df["risk_level"] == "Low").sum())
medium = int((df["risk_level"] == "Medium").sum())
high = int((df["risk_level"] == "High").sum())
avg = df["risk_score"].mean()
attention = int(df["escalation"].sum())

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Total candidates", total)
c2.metric("Low risk", low)
c3.metric("Medium risk", medium)
c4.metric("High risk", high)
c5.metric("Needs attention", attention)

tab1, tab2, tab3 = st.tabs(["Overview", "Candidate Records", "Retention Actions"])

with tab1:
    left, right = st.columns(2)
    with left:
        st.subheader("Candidate Risk Distribution")
        counts = df["risk_level"].value_counts().reindex(["Low", "Medium", "High"], fill_value=0).rename_axis("Risk Level").reset_index(name="Candidates")
        fig = px.bar(counts, x="Risk Level", y="Candidates", color="Risk Level",
                     color_discrete_map={"Low": "#22a06b", "Medium": "#e6a23c", "High": "#d9534f"},
                     text="Candidates")
        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.subheader("Risk Factor Breakdown")
        factors = [item for items in df["signals_list"] for item in items]
        if factors:
            factor_df = pd.DataFrame(Counter(factors).items(), columns=["Risk Factor", "Count"]).sort_values("Count")
            fig2 = px.bar(factor_df, x="Count", y="Risk Factor", orientation="h", text="Count")
            st.plotly_chart(fig2, use_container_width=True)
        else:
            st.info("No negative signals are available in the current records.")

    st.subheader("High-Risk Candidate Watchlist")
    high_df = df[df["risk_level"] == "High"][["candidate_name", "role", "risk_score", "priority", "escalation"]].rename(
        columns={"candidate_name": "Candidate", "role": "Role", "risk_score": "Risk Score",
                 "priority": "Retention Priority", "escalation": "Escalation Required"})
    if high_df.empty:
        st.success("There are currently no high-risk candidates.")
    else:
        st.dataframe(high_df, use_container_width=True, hide_index=True)

    st.metric("Average drop-off risk score", f"{avg:.1f}" if pd.notna(avg) else "N/A")

with tab2:
    st.subheader("Candidate Records")
    st.dataframe(
        view[["candidate_name", "email", "role", "risk_score", "risk_level", "sentiment", "engagement", "priority", "escalation"]].rename(
            columns={"candidate_name": "Candidate", "email": "Email", "role": "Role",
                     "risk_score": "Risk Score", "risk_level": "Risk Level",
                     "sentiment": "Communication Sentiment", "engagement": "Engagement",
                     "priority": "Retention Priority", "escalation": "Escalation Required"}),
        use_container_width=True, hide_index=True
    )
    st.caption(f"Showing {len(view)} of {len(df)} candidate records.")

with tab3:
    st.subheader("Recommended Retention Actions")
    if view.empty:
        st.info("No candidates match the selected filters.")
    for _, row in view.sort_values("risk_score", ascending=False, na_position="last").iterrows():
        score = row["risk_score"]
        score_text = f"{score:.0f}" if pd.notna(score) else "N/A"
        with st.expander(f'{row["candidate_name"]} · {row["risk_level"]} risk · Score {score_text}'):
            st.write("**Role:**", row["role"] or "Not provided")
            st.write("**Communication summary:**", row["summary"] or "Not available")
            st.write("**Recommended actions:**")
            if row["actions_list"]:
                for action in row["actions_list"]:
                    st.markdown(f"- {action}")
            else:
                st.write("No recommendations recorded.")
            st.write("**Follow-up timeline:**", row["timeline"] or "Not provided")
            st.write("**Escalation required:**", "Yes" if row["escalation"] else "No")
            if row["escalation_reason"]:
                st.write("**Escalation reason:**", row["escalation_reason"])
            if row["message"]:
                st.write("**Suggested candidate message:**")
                st.info(row["message"])

st.divider()
st.caption("The dashboard reads from Google Sheets. It does not modify candidate records. Refresh the page to load the latest data.")
if st.button("Refresh dashboard"):
    st.cache_data.clear()
    st.rerun()
