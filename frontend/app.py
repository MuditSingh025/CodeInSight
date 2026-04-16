import json

import requests
import streamlit as st

st.set_page_config(page_title="CodeInSight", page_icon="🔍", layout="wide")

st.markdown(
    """
    <style>
    .main .block-container {padding-top: 1.5rem;}
    .issue-card {
        border: 1px solid #2e2e2e;
        border-radius: 10px;
        padding: 12px;
        margin-bottom: 10px;
        background: #111318;
    }
    .sev-high {color: #ff6b6b; font-weight: 700;}
    .sev-medium {color: #f9c74f; font-weight: 700;}
    .sev-low {color: #90be6d; font-weight: 700;}
    </style>
    """,
    unsafe_allow_html=True,
)

API_URL = st.sidebar.text_input("Backend URL", "http://127.0.0.1:8000")
st.sidebar.caption("Start backend first: python -m uvicorn backend.main:app --reload")
st.sidebar.markdown("---")
history_limit = st.sidebar.slider("History items", min_value=5, max_value=50, value=10)

st.title("CodeInSight 🔍")
st.caption("AI-Powered Code Review & Improvement")

left, right = st.columns([2, 1])

with left:
    language = st.selectbox(
        "Language", ["python", "javascript", "typescript", "java", "go"]
    )
with right:
    use_llm = st.checkbox("Use LLM provider", value=False)

default_code = """def process(data):
    print("processing", data)  # TODO remove
    password = "abc123"
    try:
        return data["value"] / data["count"]
    except Exception:
        return None
"""

code = st.text_area("Paste code here", value=default_code, height=320)

if st.button("Run Review", type="primary"):
    with st.spinner("Analyzing code..."):
        try:
            response = requests.post(
                f"{API_URL}/review",
                json={"code": code, "language": language, "use_llm": use_llm},
                timeout=60,
            )
            response.raise_for_status()
            result = response.json()
        except Exception as exc:
            st.error(f"Request failed: {exc}")
        else:
            score_col, summary_col, model_col = st.columns([1, 2, 2])
            score_col.metric("Quality Score", f"{result['score']}/100")
            summary_col.info(result["summary"])
            model_col.caption(f"Model used: `{result['model_used']}`")

            st.markdown("### Issues")
            for issue in result["issues"]:
                severity = issue["severity"].lower()
                st.markdown(
                    (
                        "<div class='issue-card'>"
                        f"<div class='sev-{severity}'>{issue['severity'].upper()}</div>"
                        f"<div><b>{issue['category']}</b> - {issue['message']}</div>"
                        f"<div>Suggestion: {issue['suggestion']}</div>"
                        f"<div>Line: {issue.get('line_hint', '-')}</div>"
                        "</div>"
                    ),
                    unsafe_allow_html=True,
                )

            st.markdown("### Improvement Plan")
            for item in result["improvements"]:
                st.write(f"- {item}")

            with st.expander("Raw JSON response"):
                st.code(json.dumps(result, indent=2), language="json")

st.markdown("---")
st.markdown("### Recent Reviews")
try:
    history_resp = requests.get(
        f"{API_URL}/reviews", params={"limit": history_limit}, timeout=20
    )
    history_resp.raise_for_status()
    history = history_resp.json()
except Exception as exc:
    st.warning(f"Could not load history: {exc}")
else:
    if not history:
        st.info("No reviews yet. Run one review to see history here.")
    else:
        for row in history:
            st.markdown(
                f"**#{row['id']}** | `{row['language']}` | Score: **{row['score']}** | "
                f"{row['summary']}  \n"
                f"Model: `{row['model_used']}` | Created: `{row['created_at']}`"
            )
