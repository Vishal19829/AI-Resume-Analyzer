import streamlit as st
import pandas as pd

from utils.pdf_parser import extract_pdf_text
from utils.docx_parser import extract_docx_text

from utils.prompts import (
    get_single_resume_prompt,
    get_comparison_prompt,
    get_bulk_screening_prompt
)

from utils.gemini_analyzer import (
    analyze_single_resume,
    compare_resumes
)

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

ROLES = [
    "Software Engineer",
    "Frontend Developer",
    "Backend Developer",
    "Full Stack Developer",
    "Data Analyst",
    "Business Analyst",
    "Data Scientist",
    "ML Engineer",
    "AI Engineer",
    "DevOps Engineer",
    "Cloud Engineer",
    "Cybersecurity Analyst",
    "UI/UX Designer",
    "Mobile App Developer",
    "QA Engineer",
    "Other"
]

st.sidebar.title("📄 AI Resume Analyzer")

analysis_mode = st.sidebar.radio(
    "Select Analysis Mode",
    [
        "Single Resume Analysis",
        "Resume Comparison",
        "Bulk Resume Screening"
    ]
)

review_type = st.sidebar.radio(
    "Select Review Type",
    [
        "Overall Review",
        "Role-Based Review"
    ]
)

selected_role = None

if review_type == "Role-Based Review":

    selected_role = st.sidebar.selectbox(
        "Select Target Role",
        ROLES
    )

    if selected_role == "Other":
        selected_role = st.sidebar.text_input(
            "Enter Custom Role"
        )

st.sidebar.divider()

if analysis_mode == "Single Resume Analysis":

    uploaded_resume = st.sidebar.file_uploader(
        "Upload Resume",
        type=["pdf", "docx"]
    )

    analyze_button = st.sidebar.button(
        "Analyze Resume",
        use_container_width=True
    )

elif analysis_mode == "Resume Comparison":

    uploaded_resume_a = st.sidebar.file_uploader(
        "Upload Resume A",
        type=["pdf", "docx"]
    )

    uploaded_resume_b = st.sidebar.file_uploader(
        "Upload Resume B",
        type=["pdf", "docx"]
    )

    analyze_button = st.sidebar.button(
        "Compare Resumes",
        use_container_width=True
    )

else:

    uploaded_resumes = st.sidebar.file_uploader(
        "Upload Multiple Resumes",
        type=["pdf", "docx"],
        accept_multiple_files=True
    )

    sort_by = st.sidebar.radio(
        "Rank By",
        [
            "Role Match",
            "ATS Score"
        ]
    )

    analyze_button = st.sidebar.button(
        "Screen Candidates",
        use_container_width=True
    )

st.title("📄 AI Resume Analyzer")

st.markdown("""
### Welcome

Upload resumes and get:

- Resume Score
- ATS Score
- Role Match
- Skill Analysis
- Resume Comparison
- Bulk Resume Screening
- Candidate Ranking
""")

st.divider()

if analyze_button:

    if analysis_mode == "Single Resume Analysis":

        if uploaded_resume is None:
            st.warning("Please upload a resume.")
            st.stop()

        with st.spinner("Analyzing resume..."):

            extension = uploaded_resume.name.split(".")[-1].lower()

            if extension == "pdf":
                resume_text = extract_pdf_text(uploaded_resume)
            else:
                resume_text = extract_docx_text(uploaded_resume)

            prompt = get_single_resume_prompt(
                resume_text,
                review_type,
                selected_role
            )

            result = analyze_single_resume(prompt)

        st.success("Analysis Complete")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Resume Score",
                result["resume_score"]
            )
            st.progress(result["resume_score"] / 100)

        with col2:
            st.metric(
                "ATS Score",
                result["ats_score"]
            )
            st.progress(result["ats_score"] / 100)

        with col3:

            if review_type == "Role-Based Review":

                st.metric(
                    "Role Match",
                    result["role_match"]
                )

                st.progress(
                    result["role_match"] / 100
                )

        st.divider()

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("✅ Matching Skills")

            for skill in result["matching_skills"]:
                st.success(skill)

        with col2:

            st.subheader("❌ Missing Skills")

            for skill in result["missing_skills"]:
                st.error(skill)

        st.divider()

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("💪 Strengths")

            for item in result["strengths"]:
                st.write(f"• {item}")

        with col2:

            st.subheader("⚠ Weaknesses")

            for item in result["weaknesses"]:
                st.write(f"• {item}")

        st.divider()

        st.subheader("📝 AI Summary")
        st.info(result["summary"])

        st.divider()

        st.subheader("🚀 Improvement Roadmap")

        for item in result["roadmap"]:
            st.write(f"✅ {item}")

        st.divider()

        st.subheader("🎯 Interview Questions")

        for item in result["interview_questions"]:
            st.write(f"• {item}")

    elif analysis_mode == "Resume Comparison":

        if uploaded_resume_a is None or uploaded_resume_b is None:
            st.warning("Please upload both resumes.")
            st.stop()

        with st.spinner("Comparing resumes..."):

            ext_a = uploaded_resume_a.name.split(".")[-1].lower()
            ext_b = uploaded_resume_b.name.split(".")[-1].lower()

            if ext_a == "pdf":
                resume_a_text = extract_pdf_text(uploaded_resume_a)
            else:
                resume_a_text = extract_docx_text(uploaded_resume_a)

            if ext_b == "pdf":
                resume_b_text = extract_pdf_text(uploaded_resume_b)
            else:
                resume_b_text = extract_docx_text(uploaded_resume_b)

            prompt = get_comparison_prompt(
                resume_a_text,
                resume_b_text,
                review_type,
                selected_role
            )

            result = compare_resumes(prompt)

        st.success("Comparison Complete")

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("📄 Resume A")

            st.metric(
                "Resume Score",
                result["resume_a_score"]
            )

            st.metric(
                "ATS Score",
                result["resume_a_ats"]
            )

            st.metric(
                "Role Match",
                result["resume_a_role_match"]
            )

        with col2:

            st.subheader("📄 Resume B")

            st.metric(
                "Resume Score",
                result["resume_b_score"]
            )

            st.metric(
                "ATS Score",
                result["resume_b_ats"]
            )

            st.metric(
                "Role Match",
                result["resume_b_role_match"]
            )

        st.divider()

        st.subheader("🏆 Winner")
        st.success(result["winner"])

        st.divider()

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("✅ Resume A Advantages")

            for item in result["resume_a_advantages"]:
                st.write(f"• {item}")

        with col2:

            st.subheader("✅ Resume B Advantages")

            for item in result["resume_b_advantages"]:
                st.write(f"• {item}")

        st.divider()

        st.subheader("🤖 Recommendation")
        st.info(result["recommendation"])

    elif analysis_mode == "Bulk Resume Screening":

        if not uploaded_resumes:
            st.warning("Please upload resumes.")
            st.stop()

        results = []

        progress = st.progress(0)

        for index, resume in enumerate(uploaded_resumes):

            extension = resume.name.split(".")[-1].lower()

            if extension == "pdf":
                resume_text = extract_pdf_text(resume)
            else:
                resume_text = extract_docx_text(resume)

            prompt = get_bulk_screening_prompt(
                resume_text,
                selected_role
            )

            result = analyze_single_resume(prompt)

            candidate_name = result.get(
                "candidate_name",
                ""
            )

            if not candidate_name:
                candidate_name = resume.name

            results.append({
                "Candidate": candidate_name,
                "ATS Score": result["ats_score"],
                "Role Match": result["role_match"]
            })

            progress.progress(
                (index + 1) / len(uploaded_resumes)
            )

        df = pd.DataFrame(results)

        if sort_by == "Role Match":

            df = df.sort_values(
                by="Role Match",
                ascending=False
            )

        else:

            df = df.sort_values(
                by="ATS Score",
                ascending=False
            )

        df.insert(
            0,
            "Rank",
            range(1, len(df) + 1)
        )

        st.success("Bulk Screening Complete")

        top_candidate = df.iloc[0]

        st.subheader("🏆 Top Candidate")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Candidate",
                top_candidate["Candidate"]
            )

        with col2:
            st.metric(
                sort_by,
                top_candidate[sort_by]
            )

        st.divider()

        st.subheader("📊 Candidate Rankings")

        st.dataframe(
            df,
            use_container_width=True
        )