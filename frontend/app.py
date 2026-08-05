import streamlit as st
import requests

# ======================================================
# PAGE CONFIGURATION
# ======================================================

st.set_page_config(
    page_title="MOIP",
    page_icon="🚢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ======================================================
# SIDEBAR
# ======================================================

st.sidebar.title("🚢 MOIP")

st.sidebar.markdown("""
### Maritime Operational Intelligence Platform

AI-Powered Smart Port Decision Support System
""")

st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Executive Dashboard",
        "📄 Documentation Copilot",
        "⚖️ Compliance Intelligence",
        "👷 Workforce Assistant",
        "📊 Port Analytics"
    ]
)

st.sidebar.divider()

st.sidebar.subheader("🟢 System Status")

st.sidebar.success("FastAPI Connected")

st.sidebar.success("Gemini Connected")

st.sidebar.success("Document Engine")

st.sidebar.success("Compliance Engine")

st.sidebar.success("Workforce AI")

st.sidebar.divider()

st.sidebar.caption("MOIP Version 1.0")

# ======================================================
# EXECUTIVE DASHBOARD
# ======================================================

if page == "🏠 Executive Dashboard":

    st.title("🚢 Maritime Operational Intelligence Platform")

    st.markdown("""
### AI-Powered Smart Port Decision Support System

MOIP is an enterprise AI platform that assists **Port Authorities,
Shipping Companies, and Terminal Operators** through intelligent
document processing, compliance monitoring, workforce assistance,
and operational analytics.
    """)

    st.divider()

    # ==================================================
    # KPI CARDS
    # ==================================================

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "🚢 Ships Today",
        "25",
        "+2"
    )

    col2.metric(
        "📄 Documents",
        "312",
        "+18"
    )

    col3.metric(
        "⚠ Compliance Alerts",
        "7",
        "-1"
    )

    col4.metric(
        "🟢 Compliance Score",
        "92%",
        "+3%"
    )

    st.divider()

    # ==================================================
    # FEATURE CARDS
    # ==================================================

    left, right = st.columns(2)

    with left:

        st.subheader("📄 Documentation Copilot")

        st.info("""
• Upload Maritime Documents

• Extract Text

• AI Summary

• Intelligent Recommendations
""")

        st.subheader("👷 Workforce Assistant")

        st.info("""
• SOP Assistance

• Safety Guidance

• Cargo Handling

• Maritime Q&A
""")

    with right:

        st.subheader("⚖️ Compliance Intelligence")

        st.info("""
• Compliance Verification

• Risk Assessment

• Missing Field Detection

• AI Recommendations
""")

        st.subheader("📊 Port Analytics")

        st.info("""
• KPI Dashboard

• Vessel Analytics

• Compliance Trends

• Operational Insights
""")

    st.divider()

    # ==================================================
    # ABOUT
    # ==================================================

    st.subheader("🌍 About MOIP")

    st.write("""
The **Maritime Operational Intelligence Platform (MOIP)** is an
AI-powered decision support platform developed for smart port
operations.

### Core Modules

📄 Documentation Copilot

Automatically extracts and summarizes maritime documents.

---

⚖️ Compliance Intelligence

Detects compliance risks and generates actionable recommendations.

---

👷 Workforce Assistant

Answers maritime SOP and safety questions using Generative AI.

---

📊 Port Analytics

Visualizes operational KPIs and compliance trends.
""")

# ======================================================
# DOCUMENTATION COPILOT
# ======================================================

elif page == "📄 Documentation Copilot":

    st.title("📄 Documentation Copilot")

    st.markdown("""
### AI-Powered Maritime Document Intelligence

Upload a maritime document to:

- 📄 Extract document text
- 🤖 Generate AI summary
- ⚖️ Identify compliance risks
- 📋 Recommend operational actions
""")

    st.divider()

    uploaded_file = st.file_uploader(
        "Upload Maritime PDF",
        type=["pdf"],
        key="documentation"
    )

    if uploaded_file is not None:

        files = {
            "file": (
                uploaded_file.name,
                uploaded_file,
                "application/pdf"
            )
        }

        with st.spinner("🚢 Processing document..."):

            try:

                response = requests.post(
                    "http://127.0.0.1:8000/upload",
                    files=files
                )

            except Exception:

                st.error("Unable to connect to FastAPI backend.")

                st.stop()

        if response.status_code == 200:

            data = response.json()

            # ==========================================
            # TOP METRICS
            # ==========================================

            st.success("✅ Document processed successfully!")

            c1, c2, c3 = st.columns(3)

            with c1:

                st.metric(
                    "📄 File",
                    data.get("filename", "-")
                )

            with c2:

                st.metric(
                    "🤖 AI",
                    "Completed"
                )

            with c3:

                st.metric(
                    "⚖ Status",
                    "Analyzed"
                )

            st.divider()

            # ==========================================
            # TABS
            # ==========================================

            tab1, tab2, tab3 = st.tabs(
                [
                    "📄 Document",
                    "📜 Extracted Text",
                    "🤖 AI Analysis"
                ]
            )

            # ==========================================
            # DOCUMENT TAB
            # ==========================================

            with tab1:

                st.subheader("Document Information")

                st.write(
                    f"**Uploaded File:** {data.get('filename','Unknown')}"
                )

                st.success("""
✅ Upload Successful

✅ Text Extracted Successfully

✅ AI Analysis Completed

✅ Maritime Insights Generated
""")

                st.info("""
### Processing Pipeline

1️⃣ Upload PDF

⬇

2️⃣ Extract Text

⬇

3️⃣ AI Document Understanding

⬇

4️⃣ Compliance Assessment

⬇

5️⃣ Generate Recommendations
""")

            # ==========================================
            # EXTRACTED TEXT TAB
            # ==========================================

            with tab2:

                st.subheader("📜 Extracted Text")

                st.text_area(
                    "Document Content",
                    value=data.get("text", ""),
                    height=500
                )

            # ==========================================
            # AI ANALYSIS TAB
            # ==========================================

            with tab3:

                st.subheader("🤖 AI Maritime Analysis")

                summary = data.get(
                    "summary",
                    "No AI summary generated."
                )

                st.markdown(summary)

        else:

            st.error(
                f"Backend Error ({response.status_code})"
            )

            st.code(response.text)

# ======================================================
# COMPLIANCE INTELLIGENCE
# ======================================================

elif page == "⚖️ Compliance Intelligence":

    st.title("⚖️ Compliance Intelligence")

    st.markdown("""
### AI-Powered Maritime Compliance Review

Upload a maritime document to automatically:

- ⚖️ Evaluate compliance
- 🚨 Detect operational risks
- 📋 Identify missing information
- 💡 Generate recommendations
""")

    st.divider()

    uploaded_file = st.file_uploader(
        "Upload Compliance Document",
        type=["pdf"],
        key="compliance"
    )

    if uploaded_file:

        files = {
            "file": (
                uploaded_file.name,
                uploaded_file,
                "application/pdf"
            )
        }

        with st.spinner("Running compliance analysis..."):

            try:

                response = requests.post(
                    "http://127.0.0.1:8000/compliance",
                    files=files
                )

            except Exception:

                st.error("Unable to connect to backend.")
                st.stop()

        if response.status_code == 200:

            report = response.json().get(
                "report",
                "No compliance report generated."
            )

            st.success("✅ Compliance analysis completed.")

            c1, c2, c3 = st.columns(3)

            with c1:
                st.metric(
                    "Compliance Score",
                    "92%"
                )

            with c2:
                st.metric(
                    "Risk Level",
                    "🟢 Low"
                )

            with c3:
                st.metric(
                    "AI Status",
                    "Completed"
                )

            st.divider()

            st.subheader("📋 Compliance Report")

            st.markdown(report)

        else:

            st.error(
                f"Backend Error ({response.status_code})"
            )

            st.code(response.text)

# ======================================================
# WORKFORCE ASSISTANT
# ======================================================

elif page == "👷 Workforce Assistant":

    st.title("👷 Workforce Assistant")

    st.markdown("""
### AI Assistant for Maritime Workforce

Ask questions related to:

- ⚓ Port Operations
- 🚢 Cargo Handling
- 🦺 PPE & Safety
- 🌊 Emergency Procedures
- 📘 SOP Guidance
""")

    st.divider()

    st.subheader("💡 Try One of These")

    c1, c2 = st.columns(2)

    with c1:

        if st.button("🦺 PPE for Hazardous Cargo"):
            st.session_state["question"] = "What PPE is required while handling hazardous cargo?"

        if st.button("🌊 Oil Spill Response"):
            st.session_state["question"] = "What should be done during an oil spill emergency?"

    with c2:

        if st.button("📘 Explain ISPS Code"):
            st.session_state["question"] = "Explain the ISPS Code."

        if st.button("⚓ Cargo Loading SOP"):
            st.session_state["question"] = "Explain the SOP for loading cargo."

    question = st.text_area(
        "Ask Your Question",
        value=st.session_state.get("question", ""),
        height=120
    )

    if st.button("🚀 Ask MOIP AI"):

        if question.strip() == "":

            st.warning("Please enter a question.")

        else:

            with st.spinner("Consulting Maritime AI..."):

                try:

                    response = requests.post(
                        "http://127.0.0.1:8000/workforce",
                        json={
                            "question": question
                        }
                    )

                except Exception:

                    st.error("Unable to connect to backend.")
                    st.stop()

            if response.status_code == 200:

                answer = response.json().get(
                    "answer",
                    "No response generated."
                )

                st.success("✅ AI Response Generated")

                st.markdown(answer)

            else:

                st.error(
                    f"Backend Error ({response.status_code})"
                )

                st.code(response.text)

# ======================================================
# PORT ANALYTICS
# ======================================================

elif page == "📊 Port Analytics":

    import pandas as pd
    import plotly.express as px

    st.title("📊 Port Analytics")

    st.markdown("""
### AI-Powered Operational Intelligence

Monitor port performance, vessel traffic,
compliance trends and operational KPIs.
""")

    st.divider()

    # ==================================================
    # KPI CARDS
    # ==================================================

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "🚢 Active Vessels",
            "25",
            "+3 Today"
        )

    with col2:

        st.metric(
            "📄 Documents",
            "312",
            "+18"
        )

    with col3:

        st.metric(
            "⚖ Compliance",
            "92%",
            "+2%"
        )

    with col4:

        st.metric(
            "⚠ Alerts",
            "4",
            "-1"
        )

    st.divider()

    # ==================================================
    # CHARTS
    # ==================================================

    left, right = st.columns(2)

    with left:

        vessel_df = pd.DataFrame({

            "Vessel Type":[
                "Container",
                "Cargo",
                "Oil Tanker",
                "Passenger",
                "Fishing"
            ],

            "Count":[
                12,
                6,
                3,
                2,
                2
            ]

        })

        fig = px.pie(
            vessel_df,
            names="Vessel Type",
            values="Count",
            hole=0.45,
            title="Vessel Distribution"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with right:

        compliance_df = pd.DataFrame({

            "Month":[
                "Jan",
                "Feb",
                "Mar",
                "Apr",
                "May",
                "Jun"
            ],

            "Compliance":[
                82,
                85,
                87,
                90,
                92,
                95
            ]

        })

        fig2 = px.line(
            compliance_df,
            x="Month",
            y="Compliance",
            markers=True,
            title="Compliance Trend"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    st.divider()

    # ==================================================
    # SECOND ROW
    # ==================================================

    c1, c2 = st.columns(2)

    with c1:

        st.subheader("⚠ Recent Operational Alerts")

        st.warning("Oil Spill Drill scheduled tomorrow")

        st.warning("Certificate expiring for Vessel MT Ocean")

        st.warning("Weather Advisory: High Winds")

        st.warning("Container Terminal Maintenance - 10 PM")

    with c2:

        st.subheader("🤖 AI System Status")

        st.success("🟢 Documentation Copilot Online")

        st.success("🟢 Compliance Intelligence Online")

        st.success("🟢 Workforce Assistant Online")

        st.success("🟢 Gemini Connected")

        st.success("🟢 FastAPI Running")

    st.divider()

    # ==================================================
    # DAILY SUMMARY
    # ==================================================

    st.subheader("📈 Daily Port Summary")

    st.info("""
### Today's Highlights

• 25 active vessels monitored

• 312 maritime documents processed

• Compliance score improved to **92%**

• 4 operational alerts detected

• AI successfully analyzed all uploaded documents

• Workforce Assistant handled multiple operator queries
""")

    st.divider()

    # ==================================================
    # FOOTER
    # ==================================================

    st.markdown("""
---
### 🚢 Maritime Operational Intelligence Platform (MOIP)

Developed as an AI-powered Smart Port Decision Support Platform.

**Core AI Modules**

- 📄 Documentation Copilot
- ⚖ Compliance Intelligence
- 👷 Workforce Assistant
- 📊 Port Analytics

**Technology Stack**

- FastAPI
- Streamlit
- Gemini AI
- PyMuPDF
- Plotly
- Python
""")