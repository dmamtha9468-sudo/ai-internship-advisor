import streamlit as st
from env.environment import InternshipEnv
from env.models import Action

# Page config
st.set_page_config(page_title="AI Internship Advisor", layout="centered")

st.title("🚀 AI Internship Advisor")
st.write("Smart internship recommendations with skill analysis & roadmap")

# User name
name = st.text_input("Enter your name:", "Mamtha")

# Mode selection
mode = st.selectbox("Select your level:", ["Beginner", "Intermediate", "Advanced"])

# Resume strength
resume_score = st.slider("Rate your resume strength (0-10):", 5)

# Input skills
skills_input = st.text_input("Enter your skills (comma separated):", "python, ml")

if st.button("Find Best Internships"):

    skills = [s.strip().lower() for s in skills_input.split(",")]

    env = InternshipEnv()
    env.user_skills = skills

    obs = env.reset()

    # Required skills
    required_skills = {
        "AI Intern": ["python", "ml", "deep learning"],
        "Web Dev Intern": ["html", "css", "javascript"],
        "Data Analyst": ["python", "sql", "excel"]
    }

    # Roadmap
    roadmap = {
        "python": "Learn Python basics → Practice projects",
        "ml": "Learn ML algorithms → Build models",
        "deep learning": "Study Neural Networks → Try TensorFlow/PyTorch",
        "sql": "Learn SQL queries → Practice datasets",
        "excel": "Learn Excel basics → Data analysis",
        "html": "Learn HTML structure",
        "css": "Learn styling",
        "javascript": "Learn JS basics → Build mini apps"
    }

    results = []

    # Mode filtering
    if mode == "Beginner":
        allowed_jobs = ["Web Dev Intern"]
    elif mode == "Intermediate":
        allowed_jobs = ["Data Analyst", "Web Dev Intern"]
    else:
        allowed_jobs = ["AI Intern", "Data Analyst", "Web Dev Intern"]

    # Evaluate jobs
    for i, job in enumerate(obs.available_jobs):

        if job not in allowed_jobs:
            continue

        action = Action(action_type="apply", job_index=i)
        _, reward, _, _ = env.step(action)

        confidence = int(reward.score * 100 * (resume_score / 10))
        missing = [s for s in required_skills[job] if s not in skills]

        results.append({
            "job": job,
            "score": reward.score,
            "confidence": confidence,
            "feedback": reward.feedback,
            "missing": missing
        })

        env.done = False

    # Sort results
    results = sorted(results, key=lambda x: x["score"], reverse=True)

    st.subheader(f"🏆 Top Matches for {mode} Level")

    report = f"AI Internship Advisor Report for {name}\n\n"

    for idx, res in enumerate(results[:3], start=1):

        st.markdown(f"### {idx}. {res['job']}")
        st.write(f"📊 Score: {res['score']}")
        st.write(f"🎯 Confidence: {res['confidence']}%")
        st.write(f"💬 Feedback: {res['feedback']}")

        # Why this job
        st.write("💡 Why this job?")
        if res["score"] >= 0.8:
            reason = "Strong match based on your current skills"
        elif res["score"] >= 0.5:
            reason = "Moderate match — you can improve to increase chances"
        else:
            reason = "Low match — significant upskilling needed"

        st.write(reason)

        # Skill gap
        if res["missing"]:
            st.write("📉 Missing Skills:", ", ".join(res["missing"]))

            st.write("🛣️ Suggested Roadmap:")
            for skill in res["missing"]:
                if skill in roadmap:
                    st.write(f"- {roadmap[skill]}")
        else:
            st.write("🎉 Perfect match! You are ready to apply.")

        st.write("---")

        # Add to report
        report += f"{idx}. {res['job']}\n"
        report += f"Score: {res['score']}\n"
        report += f"Confidence: {res['confidence']}%\n"
        report += f"Reason: {reason}\n"
        report += f"Missing Skills: {', '.join(res['missing'])}\n\n"

    # Download button
    st.download_button(
        label="📄 Download Career Report",
        data=report,
        file_name=f"{name}_career_report.txt",
        mime="text/plain"
    )