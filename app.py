
import streamlit as st
import tempfile
import os

from matching import analyze_resume

st.title("📄 AI Resume Analyzer")

st.markdown(
    """
    <div style="text-align: center;">
        <h4>Developed By</h4>
        <p>Mohd Sadique Saifi & Mohd Uvais</p>
    </div>
    """,
    unsafe_allow_html=True
)

# Website header
st.title("📄 AI Resume Analyzer","mohd sadique saifi", " mohd uvais")
st.subheader("Smart Resume Analysis & Job Matching")

st.write(
    "Upload your resume and discover suitable job opportunities "
    "based on your skills."
)

st.divider()

# Candidate details
st.header("Candidate Information")

candidate_name = st.text_input("Candidate Name")
job_role = st.text_input("Preferred Job Role (Optional)")

# Resume upload
st.header("Upload Your Resume")

uploaded_file = st.file_uploader(
    "Choose your CV in PDF format",
    type=["pdf"]
)

# Analyze button
if st.button("🚀 Analyze My Resume", type="primary"):

    if not candidate_name.strip():
        st.warning("Please enter your candidate name.")

    elif uploaded_file is None:
        st.warning("Please upload your resume PDF.")

    else:
        temp_path = None

        try:
            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".pdf"
            ) as temp_file:

                temp_file.write(uploaded_file.getvalue())
                temp_path = temp_file.name

            with st.spinner("Analyzing your resume..."):

                candidate_skills, results = analyze_resume(temp_path)

            st.success("Resume analyzed successfully!")

            st.divider()

            # Candidate report
            st.header("Candidate Report")

            st.write("**Candidate Name:**", candidate_name)

            if job_role:
                st.write("**Preferred Role:**", job_role)

            st.subheader("Extracted Skills")

            if candidate_skills:
                st.write(", ".join(candidate_skills))
            else:
                st.warning("No skills were detected.")

            st.divider()

            # Job recommendations
            st.header("Job Recommendations")

            if not results:
                st.info("No job recommendations available.")

            for job in results:

                with st.container(border=True):

                    st.subheader(job["job_title"])

                    st.write("Company:", job["company"])

                    st.metric(
                        "Job Match Percentage",
                        f'{job["percentage"]}%'
                    )

                    st.progress(
                        int(job["percentage"])
                    )

                    st.write(
                        "**Matched Skills:**",
                        ", ".join(job["matched_skills"])
                        if job["matched_skills"]
                        else "None"
                    )

                    st.write(
                        "**Missing Skills:**",
                        ", ".join(job["missing_skills"])
                        if job["missing_skills"]
                        else "None"
                    )

            # Download report
            report = f"AI RESUME ANALYSIS REPORT\n"
            report += f"Candidate: {candidate_name}\n"
            report += f"Skills: {', '.join(candidate_skills)}\n\n"

            for job in results:
                report += f"Job: {job['job_title']}\n"
                report += f"Company: {job['company']}\n"
                report += f"Match: {job['percentage']}%\n"
                report += f"Matched: {job['matched_skills']}\n"
                report += f"Missing: {job['missing_skills']}\n\n"

            st.download_button(
                "📥 Download Analysis Report",
                data=report,
                file_name="AI_Resume_Analysis.txt",
                mime="text/plain"
            )

        except Exception as error:
            st.error(f"Analysis failed: {error}")

        finally:
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)

st.divider()

st.caption("AI Resume Analyzer | Resume Analysis & Job Matching")
