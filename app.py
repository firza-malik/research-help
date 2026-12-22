import streamlit as st
import datetime
import os
from database import init_db, save_note, get_notes,delete_note
from assignment_generator import generate_assignment, create_pdf
from email_utils import send_email
from research_paper_finder import search_research_papers
from google_ai import summarize_text_gemini
from streamlit_option_menu import option_menu
 


# page config 
st.set_page_config(page_title="Research Paper + Study Helper Agent", layout="wide")

#css
st.markdown("""
<style>
body {
    background-color: #121212;
    color: #FFFFFF;
    font-family: 'Segoe UI', sans-serif;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #1C1C1C;
    padding-top: 20px;
}
[data-testid="stSidebar"] h2 {
    color: #1E88E5;
    text-align: center;
    font-weight: bold;
}

/* Buttons */
.stButton>button {
    background: linear-gradient(90deg, #1E88E5, #1565C0);
    color: white;
    border-radius: 8px;
    padding: 10px 20px;
    font-weight: bold;
    font-size: 15px;
    border: none;
    transition: 0.3s;
}
.stButton>button:hover {
    background: linear-gradient(90deg, #42A5F5, #1E88E5);
    transform: scale(1.05);
}

/* Inputs & Textarea */
.stTextInput>div>div>input, .stTextArea textarea {
    background-color: #2C2C2C;
    color: white;
    border-radius: 8px;
    padding: 8px;
}

/* Headings */
h1, h2, h3 {
    color: #1E88E5;
}

/* Expander */
.streamlit-expanderHeader {
    background-color: #2a2a2a;
    color: #ffffff;
    font-weight: bold;
}

/* Scrollable Box */
.scroll-box {
    background:#1E1E1E;
    padding:15px;
    border-radius:10px;
    color:white;
    max-height:300px;
    overflow:auto;
    font-size:14px;
}

/* Research Paper Card */
.paper-card {
    background: #1F1F1F;
    padding: 15px;
    border-radius: 10px;
    margin-bottom: 10px;
    border: 1px solid #1E88E5;
}
.paper-title {
    font-size: 18px;
    font-weight: bold;
    color: #42A5F5;
}
.paper-meta {
    font-size: 14px;
    color: #BBBBBB;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)

#db
init_db()

# side bar 
with st.sidebar:
    st.image("https://img.icons8.com/color/96/artificial-intelligence.png", width=100)
    st.markdown("<h2 style='text-align:center;'>📚 Study Helper</h2>", unsafe_allow_html=True)
    selected = option_menu(
        menu_title="Main Menu",
        options=[
            "Topic Summary", 
            "Research Papers", 
            "Assignment Generator", 
            "Notes", 
            "Smart Planner",
            "helper Bot"   #  New option added
        ],
        icons=["book", "search", "file-earmark-text", "sticky", "calendar", "robot"], #  icon for chatbot
        menu_icon="cast",
        default_index=0,
        styles={
            "container": {"background-color": "#1C1C1C"},
            "menu-title": {"color": "#FFFFFF", "font-size": "20px", "font-weight": "bold"},
            "icon": {"color": "#1E88E5", "font-size": "20px"},
            "nav-link": {"font-size": "16px", "color": "#FFFFFF", "text-align": "left", "margin": "5px"},
            "nav-link-selected": {"background-color": "#1E88E5", "color": "white"},
        }
    )


# topic summary
if selected == "Topic Summary":
    st.markdown("<h1>📝 Topic Understanding & Summarization</h1>", unsafe_allow_html=True)
    topic = st.text_input("Enter your study topic:")
    if st.button("🔍 Summarize Topic"):
        if topic:
            with st.spinner("Generating summary using Gemini API..."):
                short_summary = summarize_text_gemini(topic, short=True)
                detailed_summary = summarize_text_gemini(topic, short=False)
            st.subheader(" Short Summary:")
            st.success(short_summary)
            st.subheader("Detailed Explanation:")
            st.info(detailed_summary)
            st.markdown(f"🌐 **Additional Resources:** [Google Search](https://www.google.com/search?q={topic})")
        else:
            st.warning("⚠ Please enter a topic!")

# RESEARCH PAPERS 
elif selected == "Research Papers":
    st.markdown("<h1>🔍 Research Paper Finder</h1>", unsafe_allow_html=True)
    topic = st.text_input("Enter topic for research papers:")
    source_filter = st.selectbox("Select Source", ["All", "arXiv", "Semantic Scholar", "CrossRef"])
    
    if st.button(" Find Papers"):
        if topic:
            with st.spinner("Fetching research papers..."):
                papers = search_research_papers(topic)
            
            if papers:
                filtered_papers = [p for p in papers if source_filter == "All" or p['source'] == source_filter]
                
                if not filtered_papers:
                    st.warning("⚠ No papers found for this source.")
                else:
                    for p in filtered_papers:
                        st.markdown(f"""
                        <div class="paper-card">
                            <div class="paper-title">{p['title']}</div>
                            <div class="paper-meta"><b>Authors:</b> {p['authors']} | <b>Year:</b> {p['year']} | <b>Source:</b> {p['source']}</div>
                            <p>{p['summary']}</p>
                            <a href="{p['link']}" target="_blank" style="color:#42A5F5;">🔗 View Paper</a>
                        </div>
                        """, unsafe_allow_html=True)
            else:
                st.warning("❌ No papers found!")
        else:
            st.warning("⚠ Please enter a topic!")

# assgnment generator 
elif selected == "Assignment Generator":
    st.markdown("<h1>📄 Assignment Generator</h1>", unsafe_allow_html=True)

    if "assignment" not in st.session_state:
        st.session_state.assignment = ""
    if "edit_mode" not in st.session_state:
        st.session_state.edit_mode = False

    topic = st.text_input("Enter topic for assignment:")
    word_limit = st.slider("Select Word Limit", 300, 1500, 800, 100)

    if st.button(" Generate Assignment"):
        if topic:
            with st.spinner("Generating assignment using Gemini API..."):
                content = generate_assignment(topic, word_limit)
                st.session_state.assignment = (
                    content.replace("**", "").replace("#", "")
                           .replace("–", "-").replace("—", "-")
                           .replace("’", "'").replace("“", '"').replace("”", '"')
                )
                st.session_state.edit_mode = False
        else:
            st.warning("⚠ Please enter a topic!")

    if st.session_state.assignment:
        st.markdown("<h3 style='color:#1E88E5;'>Generated Assignment:</h3>", unsafe_allow_html=True)
        st.markdown(f"<div class='scroll-box'>{st.session_state.assignment}</div>", unsafe_allow_html=True)

        if not st.session_state.edit_mode:
            if st.button("✏ Edit Assignment"):
                st.session_state.edit_mode = True

        if st.session_state.edit_mode:
            edited = st.text_area("Edit your assignment:", value=st.session_state.assignment, height=300)
            if st.button(" Save Changes"):
                st.session_state.assignment = edited
                st.session_state.edit_mode = False
                st.success(" Changes saved!")

        if st.button("⬇ Download PDF"):
            pdf_file = create_pdf(st.session_state.assignment)
            if os.path.exists(pdf_file):
                with open(pdf_file, "rb") as file:
                    st.download_button("📥 Download Assignment PDF", file, "assignment.pdf", mime="application/pdf")

        st.markdown("### Send Assignment via Email")
        receiver = st.text_input("Enter recipient email:")
        if st.button(" Send Email"):
            if receiver:
                pdf_file = create_pdf(st.session_state.assignment)
                if os.path.exists(pdf_file):
                    with st.spinner("Sending email..."):
                        result = send_email(receiver, "Your Assignment", "Please find attached your assignment.", pdf_file)
                    st.success(result)
                else:
                    st.error(" Could not create PDF file.")
            else:
                st.warning("⚠ Please enter recipient email.")

# Notes
elif selected == "Notes":
    st.markdown("<h1>🗒 Your Notes</h1>", unsafe_allow_html=True)

    # Add new note
    new_note = st.text_area("✍ Write a new note:")
    if st.button("💾 Save Note"):
        if new_note.strip():
            save_note(new_note)
            st.success("✅ Note saved!")
        else:
            st.warning("⚠ Please write something before saving.")

    # Display saved notes
    notes = get_notes()
    if notes:
        for n in notes:
            with st.expander(f"📝 Note {n[0]}"):
                st.write(n[1])

                #  Download button
                st.download_button(
                    label="📥 Download Note",
                    data=n[1],
                    file_name=f"note_{n[0]}.txt",
                    mime="text/plain"
                )

                # Delete button
                if st.button(f"🗑 Delete Note {n[0]}", key=f"del_{n[0]}"):
                    delete_note(n[0])
                    st.success(f"Note {n[0]} deleted!")
                    st.rerun()
    else:
        st.info("📌 No notes available yet. Add some notes!")


# Smart planner
elif selected == "Smart Planner":
    st.markdown("<h1>🗓 Smart Planner</h1>", unsafe_allow_html=True)

    if "tasks" not in st.session_state:
        st.session_state.tasks = []

    task_name = st.text_input("📌 Task/Assignment Name:")
    deadline = st.date_input("Select deadline:")

    if st.button("➕ Add Task"):
        if task_name.strip():
            st.session_state.tasks.append({"task": task_name, "deadline": deadline})
            st.success(f" Task '{task_name}' added!")
        else:
            st.warning("⚠ Please enter a task name!")

    if st.session_state.tasks:
        st.markdown("### 📋 Your Planned Tasks")
        today = datetime.date.today()
        for i, t in enumerate(st.session_state.tasks):
            remaining_days = (t["deadline"] - today).days
            st.markdown(f"**{t['task']}** - ⏳ Deadline: {t['deadline']} - 📅 Remaining Days: {remaining_days}")
            st.progress(max(0, min(100, int(((30 - remaining_days) / 30) * 100))))
#  helper bot 
elif selected == "helper Bot":
    st.markdown("<h1>🤖helper Bot</h1>", unsafe_allow_html=True)

    chatbase_agent_id = "MzDJ_ucFjKQ5sefAeKvQt" 

    st.markdown(
        f"""
        <iframe
            src="https://www.chatbase.co/chatbot-iframe/{chatbase_agent_id}"
            width="100%"
            height="800px"
            style="border:none; border-radius:10px;"
            allow="microphone">
        </iframe>
        """,
        unsafe_allow_html=True
    )
