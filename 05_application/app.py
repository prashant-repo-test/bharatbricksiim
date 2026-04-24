import os
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="BharatBricks Sales App", layout="wide")

st.title("BharatBricks — Sales Explorer")
st.caption("A tiny Databricks App that embeds the AI/BI dashboard built in the workshop.")

DASHBOARD_URL = os.getenv("DASHBOARD_URL", "").strip()

with st.sidebar:
    st.header("Setup")
    st.write(
        "Set the `DASHBOARD_URL` environment variable in `app.yaml` to the "
        "**embed URL** of your published AI/BI dashboard."
    )
    st.code("DASHBOARD_URL=https://<workspace>.cloud.databricks.com/embed/dashboardsv3/<id>")

if not DASHBOARD_URL:
    st.warning(
        "No DASHBOARD_URL is configured yet. Update `app.yaml` with your published dashboard URL "
        "and redeploy the app."
    )
else:
    components.iframe(DASHBOARD_URL, height=900, scrolling=True)

st.divider()
st.markdown(
    """
    **Next ideas for participants**
    - Add a Streamlit filter (e.g. a `store_location` dropdown) and pass it to the dashboard as a URL parameter.
    - Add a second tab that calls the agent endpoint from `04_agent`.
    - Add an auth check that prints the logged-in user's email.
    """
)
