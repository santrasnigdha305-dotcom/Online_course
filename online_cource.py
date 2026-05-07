import streamlit as st
import pandas as pd
import time

# Page Config
st.set_page_config(page_title="Online Course Portal", layout="wide")

# CSS for UI/UX, Glowing Buttons and Glassmorphism
def set_design():
    st.markdown(
        """
        <style>
        .stApp {
            background: linear-gradient(rgba(0, 0, 0, 0.8), rgba(0, 0, 0, 0.8)), 
                        url("https://images.unsplash.com/photo-1517245386807-bb43f82c33c4?ixlib=rb-4.0.3&auto=format&fit=crop&w=1470&q=80");
            background-size: cover;
            color: white;
        }
        [data-testid="stSidebar"] {
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(15px);
            border-right: 1px solid rgba(255, 255, 255, 0.1);
        }
        .profile-img {
            display: block; margin: auto; width: 100px; height: 100px;
            border-radius: 50%; border: 3px solid #00d2ff;
            box-shadow: 0 0 20px rgba(0, 210, 255, 0.6);
        }
        div.stButton > button {
            background-color: rgba(255, 255, 255, 0.05);
            color: white; border: 1px solid #00d2ff;
            border-radius: 10px; width: 100%; padding: 10px;
            transition: 0.4s; box-shadow: 0 0 10px #00d2ff;
        }
        div.stButton > button:hover {
            background-color: #00d2ff; color: black;
            box-shadow: 0 0 30px #00d2ff;
        }
        .glass-card {
            background: rgba(255, 255, 255, 0.1); padding: 25px;
            border-radius: 15px; border: 1px solid rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(10px); margin-bottom: 20px;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

set_design()

# --- Authentication Logic ---
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False

def login():
    st.markdown("<br><br>", unsafe_allow_html=True)
    col_l, col_r = st.columns([1, 1.5]) # Centering the login box a bit
    with col_l:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.title("🔐 Student Login")
        user_id = st.text_input("Enter Student ID")
        password = st.text_input("Password", type="password")
        
        if st.button("Login"):
            # Added your specific password constraint
            if password == "789789":
                if user_id:
                    st.session_state.logged_in = True
                    st.session_state.user_id = user_id
                    st.rerun()
                else:
                    st.error("Please enter a Student ID")
            else:
                st.error("Incorrect Password! Access Denied.")
        st.markdown("</div>", unsafe_allow_html=True)

def logout():
    st.session_state.logged_in = False
    st.rerun()

# --- Main App ---
if not st.session_state.logged_in:
    login()
else:
    # Load Data
    @st.cache_data
    def load_data():
        df = pd.read_csv("analyzed_feedback.csv")
        return df

    df = load_data()

    # --- SIDEBAR ---
    with st.sidebar:
        st.markdown('<img src="https://www.w3schools.com/howto/img_avatar.png" class="profile-img">', unsafe_allow_html=True)
        st.markdown(f"<h3 style='text-align: center;'>Welcome, {st.session_state.user_id}</h3>", unsafe_allow_html=True)
        
        st.markdown("---")
        # Course Selection right below profile
        st.markdown("### 🎯 Course ID Selection")
        selected_id = st.selectbox("Select ID", options=df['course_id'].unique())
        
        st.markdown("---")
        # Navigation
        menu = st.radio("Navigation Menu", ["🏠 Dashboard","📚 My Courses","🔍 Explore Courses","📈 Analytics", "🔔 Notifications","🏆 Certificate"])
        
        st.markdown("---")
        if st.button("🚪 Logout"):
            logout()

    # Data for selected course
    course_data = df[df['course_id'] == selected_id].iloc[0]

    # --- PAGES ---
# --- DASHBOARD SECTION (Strictly as requested) ---

    
    if menu == "🏠 Dashboard":
        st.markdown("<h1 style='color: #00d2ff;'>LMS Student Portal</h1>", unsafe_allow_html=True)
        
        col1, col2 = st.columns([2.5, 1])
        
        with col1:
            # Course Main Info
            st.markdown(f"""
            <div class="glass-card">
                <h2 style='color: #00d2ff;'>{course_data['course_title']}</h2>
                <p style='font-size: 18px;'><b>Subject:</b> {course_data['subject']}</p>
                <p><b>Level:</b> {course_data['level']} | <b>Duration:</b> {course_data['content_duration']} Hours</p>
                <br>
                <a href="{course_data['url']}" target="_blank" style="color:#ff007b; font-weight: bold; text-decoration: none; font-size: 18px;">Launch Course Content →</a>
            </div>
            """, unsafe_allow_html=True)
            
            # Feedback/Review Section
            st.markdown(f"""
            <div class="glass-card">
                <p style='font-style: italic; opacity: 0.9;'>"{course_data['review']}"</p>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            # Stats Card
            st.markdown('<div class="glass-card" style="padding: 15px;">', unsafe_allow_html=True)
            st.write("Total Students")
            st.markdown(f"<h2 style='color: white;'>{course_data['num_subscribers']:,}</h2>", unsafe_allow_html=True)
            st.write("Total Reviews")
            st.markdown(f"<h2 style='color: white;'>{course_data['num_reviews']:,}</h2>", unsafe_allow_html=True)
            st.write("Total Lectures")
            st.markdown(f"<h2 style='color: white;'>{course_data['num_lectures']}</h2>", unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Interaction Buttons
            if st.button("📝 Take Quiz"):
                st.session_state.quiz_active = True # Activate quiz section
                
            if st.button("💬 Contact Mentor"):
                
                st.info("📞 Call Mentor at: +91 98765 478xx")

        # --- QUIZ SECTION ---
        if st.session_state.quiz_active:
            st.markdown("---")
            st.markdown("## 📝 Course Final Quiz")
            
            # Quiz Questions
            quiz_questions = [
                {"q": "What is the primary focus of this course?", "o": ["Finance", "Art", "Music", "Science"], "a": "Finance"},
                {"q": f"Level of '{course_data['course_title']}' is?", "o": ["Beginner", "All Levels", "Expert"], "a": str(course_data['level'])},
                {"q": "SQL is used for managing?", "o": ["Databases", "Hardware", "Images"], "a": "Databases"},
                {"q": "Python library for Data Analysis?", "o": ["Pandas", "PyGame", "Django"], "a": "Pandas"},
                {"q": "What is the subject of this course?", "o": [str(course_data['subject']), "Health", "Cooking"], "a": str(course_data['subject'])},
                {"q": "Sentiment of the review provided?", "o": ["Positive", "Neutral", "Negative"], "a": str(course_data['sentiment'])},
                {"q": "Primary key in a database must be?", "o": ["Unique", "Duplicate", "Null"], "a": "Unique"},
                {"q": "Matplotlib is used for?", "o": ["Visualization", "Testing", "Email"], "a": "Visualization"},
                {"q": "LMS stands for?", "o": ["Learning Management System", "Long Music System", "None"], "a": "Learning Management System"},
                {"q": "Final step in Data Science project?", "o": ["Deployment", "Cleaning", "Coffee Break"], "a": "Deployment"}
            ]

            for i, item in enumerate(quiz_questions):
                st.markdown(f"<div class='glass-card'><b>Question {i+1}: {item['q']}</b></div>", unsafe_allow_html=True)
                user_ans = st.radio(f"Select option:", item['o'], key=f"q_dash_{i}")
                
                if st.button(f"Submit Q{i+1}", key=f"btn_dash_{i}"):
                    if user_ans == item['a']:
                        st.success("✅ Correct!")
                    else:
                        st.error(f"❌ Wrong! Correct: {item['a']}")
                st.markdown("<br>", unsafe_allow_html=True)
            
            if st.button("Close Quiz"):
                st.session_state.quiz_active = False
                st.rerun()
                
    # --- PERFECT & CREATIVE MY COURSES PAGE ---
    elif menu == "📚 My Courses":
        st.markdown("<h1 style='color: #00d2ff; text-shadow: 2px 2px 10px rgba(0,210,255,0.5);'>📚 My Learning Journey</h1>", unsafe_allow_html=True)
        
        # 1. statistical metric row
        col_m1, col_m2, col_m3 = st.columns(3)
        col_m1.metric("Total Enrolled", "4")
        col_m2.metric("Hours Spent", "12.5h")
        col_m3.metric("Certificates", "1")
        
        st.markdown("<br>", unsafe_allow_html=True)

        # 2. course data 
        if not df.empty:
            # we are showing 3 random courses from the dataset as "My Courses" (you can replace this logic with actual enrolled courses from your database)
            display_courses = df.sample(3)
            
            for index, row in display_courses.iterrows():
                
                import random
                prog = random.randint(30, 90)
                
                # degigning each course card with glassmorphism and progress bar
                st.markdown(f"""
                <div style="
                    background: rgba(255, 255, 255, 0.05); 
                    padding: 25px; 
                    border-radius: 15px; 
                    border: 1px solid rgba(0, 210, 255, 0.2); 
                    margin-bottom: 5px;
                    position: relative;
                ">
                    <div style="display: flex; justify-content: space-between; align-items: flex-start;">
                        <div>
                            <h3 style="margin: 0; color: #00d2ff; font-size: 22px;">{row['course_title']}</h3>
                            <p style="margin: 8px 0; font-size: 14px; color: #bbb;">
                                <b>Subject:</b> {row['subject']} | <b>Level:</b> {row['level']}
                            </p>
                            <p style="margin: 0; font-size: 14px; color: #f0f0f0; font-weight: bold;">
                                Course Progress: {prog}%
                            </p>
                        </div>
                        <div style="
                            background: #00d2ff; 
                            color: black; 
                            padding: 3px 12px; 
                            border-radius: 20px; 
                            font-size: 11px; 
                            font-weight: bold;
                            box-shadow: 0 0 10px rgba(0,210,255,0.4);
                        ">ACTIVE</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                # 3. progress (Streamlit Widgets)
                
                st.progress(prog / 100)
                
                c1, c2 = st.columns([1, 4])
                with c1:
                    if st.button(f"Continue", key=f"cont_{index}", use_container_width=True):
                        st.balloons()
                        st.toast(f"Opening: {row['course_title']}")
                
                st.markdown("<br>", unsafe_allow_html=True)
        else:
            st.warning("No courses found in your database. Please check your dataset.")

        # 4.footer
        st.markdown("---")
        st.markdown("<p style='text-align: right; opacity: 0.5;'>LMS Final Project Submission | 2026</p>", unsafe_allow_html=True)
    
   # --- DYNAMIC EXPLORE COURSES PAGE ---
# --- DYNAMIC EXPLORE COURSES PAGE ---
    elif menu == "🔍 Explore Courses":
        # Initializing session state for course selection and success notification
        if 'selected_course' not in st.session_state:
            st.session_state.selected_course = None
        if 'show_success' not in st.session_state:
            st.session_state.show_success = False

        # 1. learning content page (when a course is selected)
        if st.session_state.selected_course is not None:
            course = st.session_state.selected_course
            
            # success notification for enrollment
            if st.session_state.show_success:
                st.success(f"Successfully Enrolled in {course['course_title']}!")
                st.balloons()
                st.session_state.show_success = False # reset after showing once

            # back button to return to course library
            if st.button("⬅️ Back to Library"):
                st.session_state.selected_course = None
                st.rerun()

            st.markdown(f"<h1 style='color: #00d2ff;'>📖 Learning Portal: {course['course_title']}</h1>", unsafe_allow_html=True)
            
            # learning content layout with video, description and resources
            col_l, col_r = st.columns([2, 1])
            
            with col_l:
                st.markdown("### 🎥 Course Video")
                
                st.video("https://www.youtube.com/watch?v=5MgBikgcWnY") # Placeholder video
                
                st.markdown("### 📝 Course Description")
                st.write(f"This course on {course['subject']} is designed to take you from basic to advanced level. Explore the modules and complete the workbook below.")

            with col_r:
                st.markdown("### 📂 Resources")
                st.info("Download and complete the workbook for this course.")
                
                # workbook content with enhanced details and formatting (as per your request)
                # --- WORKBOOK SECTION (WITH ENHANCED DETAILS) ---
                with st.expander(f"📥 {course['course_title']} - Workbook", expanded=True):
                    st.write("Click below to open the practice materials.")
                    
                    # formatted workbook content with course details, learning objectives, and assignment task
                    workbook_content = f"""
                    ==========================================
                    OFFICIAL COURSE WORKBOOK: {course['course_title']}
                    ==========================================
                    Subject: {course['subject']}
                    Level: {course['level']}
                    Course ID: {course['course_id']}
                    
                    ------------------------------------------
                    1. COURSE OVERVIEW
                    ------------------------------------------
                    - Total Lectures: {course['num_lectures']}
                    - Total Duration: {course['content_duration']} Hours
                    - Student Sentiment: {course['sentiment']}
                    
                    ------------------------------------------
                    2. LEARNING OBJECTIVES
                    ------------------------------------------
                    * Master the core concepts of {course['subject']}.
                    * Complete the hands-on exercises provided in the dashboard.
                    * Analyze real-world data points related to this topic.
                    
                    ------------------------------------------
                    3. ASSIGNMENT TASK
                    ------------------------------------------
                    Task: Based on your learning from the first 5 lectures,
                    write a 300-word summary of the key takeaways and
                    upload it to the 'Project Submission' portal.
                    
                    ------------------------------------------
                    4. IMPORTANT RESOURCES
                    ------------------------------------------
                    - Access the Video Portal: [In-App Player]
                    - Support Forum: Available in Sidebar
                    - Certification Eligibility: 100% Progress Required
                    
                    ------------------------------------------
                    Date of Issue: May 2026
                    Verified by: LMS EduStream AI System
                    ==========================================
                    """
                    
                    #download button for workbook
                    st.download_button(
                        label="Download Full Workbook (TXT/PDF)",
                        data=workbook_content,
                        file_name=f"{course['course_title']}_Workbook.txt",
                        mime="text/plain",
                        use_container_width=True
                    )

        # 2. main explore courses page (when no course is selected)
        else:
            st.markdown("<h1 style='color: #00d2ff; text-shadow: 2px 2px 10px rgba(0,210,255,0.5);'>🔍 Explore Our Course Library</h1>", unsafe_allow_html=True)
            
            # displaying courses in a card-based layout with 3 cards per row (as per your request)
            # we will show the first 6 courses from the dataset for exploration (you can implement pagination or infinite scroll for larger datasets)
            if not df.empty:
                rows = len(df.head(6)) // 3 + (1 if len(df.head(6)) % 3 > 0 else 0)
                for i in range(rows):
                    cols = st.columns(3)
                    for j in range(3):
                        idx = i * 3 + j
                        if idx < len(df):
                            row = df.iloc[idx]
                            with cols[j]:
                                # designing each course card with enhanced details and styling (as per your request)
                                st.markdown(f"""
                                <div style="background: rgba(255, 255, 255, 0.05); padding: 15px; border-radius: 15px; border: 1px solid rgba(0, 210, 255, 0.1); min-height: 250px; margin-bottom: 10px;">
                                    <h5 style="color: #00d2ff; height: 50px; overflow: hidden;">{row['course_title']}</h5>
                                    <p style="font-size: 12px; color: #aaa;">Subject: {row['subject']}</p>
                                    <p style="font-size: 14px; font-weight: bold; color: #00ff7f;">⭐ {row['sentiment']}</p>
                                    <p style="font-size: 11px; color: #888;">Lectures: {row['num_lectures']} | Duration: {row['content_duration']}h</p>
                                </div>
                                """, unsafe_allow_html=True)
                                
                                # enrollment button for each course card
                                if st.button("Enrol Now", key=f"enrol_{row['course_id']}", use_container_width=True):
                                    st.session_state.selected_course = row
                                    st.session_state.show_success = True
                                    st.rerun()
    # --- ADVANCED DIFFERENT ANALYTICS PAGE ---
    elif menu == "📈 Analytics":
        st.markdown("<h1 style='color: #00d2ff; text-shadow: 2px 2px 10px rgba(0,210,255,0.5);'>📈 Learning Analytics & Insights</h1>", unsafe_allow_html=True)
        
        # 1.statistical metrics row
        col_m1, col_m2, col_m3, col_m4 = st.columns(4)
        with col_m1:
            st.metric("Avg. Duration", f"{df['content_duration'].mean():.1f} Hrs")
        with col_m2:
            st.metric("Avg. Price", f"${df['price'].mean():.1f}")
        with col_m3:
            st.metric("Total Students", f"{df['num_subscribers'].sum() // 1000}K+")
        with col_m4:
            sentiment_val = df['sentiment'].value_counts().idxmax()
            st.metric("Top Sentiment", sentiment_val)

        st.markdown("---")

        # 2. (Pie Chart)
        col_c1, col_c2 = st.columns(2)
        
        with col_c1:
            st.subheader("🎯 Course Level Distribution")
            level_counts = df['level'].value_counts()
            import plotly.express as px # Plotly for interactive charts
            fig1 = px.pie(level_counts, values=level_counts.values, names=level_counts.index, 
                         hole=0.4, color_discrete_sequence=px.colors.sequential.RdBu)
            fig1.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', 
                              font_color="white", showlegend=False, margin=dict(t=0, b=0, l=0, r=0))
            st.plotly_chart(fig1, use_container_width=True)

        with col_c2:
            st.subheader("📊 Sentiment Analysis by Subject")
            # sentiment distribution grouped by subject
            sentiment_data = df.groupby(['subject', 'sentiment']).size().reset_index(name='counts')
            fig2 = px.bar(sentiment_data, x="subject", y="counts", color="sentiment", 
                         barmode="group", color_discrete_map={'Positive': '#00ff7f', 'Neutral': '#00d2ff', 'Negative': '#ff4b4b'})
            fig2.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', 
                              font_color="white", margin=dict(t=20, b=20, l=20, r=20))
            st.plotly_chart(fig2, use_container_width=True)

        st.markdown("---")

        # 3. (Price vs Subscribers)
        st.subheader("💡 Relationship: Price vs Popularity")
        fig3 = px.scatter(df, x="price", y="num_subscribers", color="subject", 
                         size="num_reviews", hover_name="course_title", log_y=True)
        fig3.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font_color="white")
        st.plotly_chart(fig3, use_container_width=True)

        # 4.  (Selected Course)
        st.markdown(f"### 🔍 Detailed Insights for: {course_data['course_title']}")
        c_col1, c_col2 = st.columns(2)
        with c_col1:
            st.info(f"**Issue Detected:** {course_data['issue_type']}")
            st.write(f"This course belongs to Cluster {course_data['cluster']}, indicating specific patterns in student feedback.")
        with c_col2:
            
            progress = min(course_data['num_reviews'] / 500, 1.0)
            st.write("Review Engagement Score")
            st.progress(progress)
  

   # --- ADVANCED & ERROR-FREE NOTIFICATION PAGE ---
    elif menu == "🔔 Notifications":
        st.markdown("<h1 style='color: #00d2ff; text-shadow: 2px 2px 10px rgba(0,210,255,0.5);'>🔔 Student Notifications</h1>", unsafe_allow_html=True)

        # 1. notifications list (we will use session state to store and manipulate notifications)
        if 'notifications_list' not in st.session_state:
            st.session_state.notifications_list = [
                {"icon": "📢", "title": "Final Project Deadline", "desc": "LMS Final Project submission is due in 3 days.", "time": "10 mins ago", "type": "urgent"},
                {"icon": "✅", "title": "Assignment Evaluated", "desc": f"Your performance in {course_data['subject']} has been updated.", "time": "2 hours ago", "type": "success"},
                {"icon": "💡", "title": "Learning Tip", "desc": "Consistent practice with SQL queries improves retention. Check the practice lab!", "time": "3 days ago", "type": "info"},
                {"icon": "🏆", "title": "Badge Unlocked", "desc": "You have earned the 'Database Explorer' badge.", "time": "Yesterday", "type": "success"}
            ]

        # 2. buttons (Clear All and Refresh Feed)
        col_btn1, col_btn2 = st.columns([1, 1])
        
        with col_btn1:
            # Clear All
            if st.button("🗑️ Clear All", use_container_width=True):
                st.session_state.notifications_list = []
                st.rerun()

        with col_btn2:
            # Refresh Feed (simulate fetching new notifications)
            if st.button("🔄 Refresh Feed", use_container_width=True):
                st.session_state.notifications_list = [
                    {"icon": "📢", "title": "New Announcement", "desc": "Tomorrow is a scheduled maintenance for the LMS portal.", "time": "Just now", "type": "urgent"},
                    {"icon": "📝", "title": "Quiz Update", "desc": f"New quiz added for {course_data['course_title']}.", "time": "5 mins ago", "type": "info"},
                    {"icon": "✅", "title": "Verified", "desc": "Your profile information has been verified.", "time": "1 hour ago", "type": "success"}
                ]
                st.rerun()

        st.markdown("---")

        # 3. notifications display logic with styling based on type (urgent, success, info)
        if not st.session_state.notifications_list:
            # when there are no notifications, show a friendly message
            st.info("No new notifications. Your inbox is clean! ✨")
        else:
            for i, note in enumerate(st.session_state.notifications_list):
                # type
                border_color = "#00d2ff" 
                if note['type'] == "urgent": border_color = "#ff4b4b"
                elif note['type'] == "success": border_color = "#00ff7f"

                st.markdown(f"""
                <div style="
                    background: rgba(255, 255, 255, 0.05); 
                    padding: 15px; 
                    border-radius: 12px; 
                    border-left: 6px solid {border_color}; 
                    margin-bottom: 12px; 
                    backdrop-filter: blur(8px);
                    border-top: 1px solid rgba(255, 255, 255, 0.1);
                ">
                    <div style="display: flex; align-items: flex-start;">
                        <div style="font-size: 28px; margin-right: 15px; padding-top: 5px;">{note['icon']}</div>
                        <div style="flex-grow: 1;">
                            <h4 style="margin: 0; color: #00d2ff; font-family: 'Segoe UI', sans-serif;">{note['title']} <span style='font-size: 12px; color: #888; font-weight: normal; float: right;'>🔗</span></h4>
                            <p style="margin: 5px 0; color: #f0f0f0; font-size: 14px; line-height: 1.4;">{note['desc']}</p>
                            <small style="color: #888; font-size: 12px;">🕒 {note['time']}</small>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
        
    elif menu == "🏆 Certificate":
        st.header("🎓 Official Certification")
        
        # --- HTML Display ---
        st.markdown(f"""
        <div style="border: 10px double #00d2ff; padding: 40px; text-align: center; background: white; color: #333; border-radius: 15px; box-shadow: 0 0 30px rgba(0,0,0,0.5);">
            <h1 style="color: #222; margin-bottom: 10px;">CERTIFICATE OF COMPLETION</h1>
            <p style="font-size: 18px;">This honor is proudly presented to</p>
            <h2 style="color: #00d2ff; font-size: 36px; margin: 10px 0;">Student ID: {st.session_state.user_id}</h2>
            <p style="font-size: 18px;">for achieving excellence and successfully completing the course</p>
            <h3 style="font-style: italic; color: #444;">{course_data['course_title']}</h3>
            <p style="margin-top: 30px; font-weight: bold;">Awarded on: May 5, 2026</p>
            <div style="margin-top: 40px; border-top: 2px solid #333; width: 200px; margin-left: auto; margin-right: auto;">
                <p style="font-family: 'Brush Script MT', cursive; font-size: 20px;">LMS Academic Director</p>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)

        # --- PDF Generation Logic ---
        from fpdf import FPDF
        
        def create_pdf():
            pdf = FPDF(orientation='L', unit='mm', format='A4')
            pdf.add_page()
            
            # border deginer
            pdf.set_line_width(2)
            pdf.set_draw_color(0, 210, 255) # তোমার নীল রঙ
            pdf.rect(10, 10, 277, 190)
            
            # content
            pdf.set_font('Arial', 'B', 30)
            pdf.ln(30)
            pdf.cell(0, 10, 'CERTIFICATE OF COMPLETION', 0, 1, 'C')
            
            pdf.set_font('Arial', '', 15)
            pdf.ln(10)
            pdf.cell(0, 10, 'This honor is proudly presented to', 0, 1, 'C')
            
            pdf.set_font('Arial', 'B', 25)
            pdf.set_text_color(0, 210, 255)
            pdf.cell(0, 20, f'Student ID: {st.session_state.user_id}', 0, 1, 'C')
            
            pdf.set_font('Arial', '', 15)
            pdf.set_text_color(0, 0, 0)
            pdf.cell(0, 10, 'for achieving excellence and successfully completing the course', 0, 1, 'C')
            
            pdf.set_font('Arial', 'I', 18)
            pdf.cell(0, 15, f"{course_data['course_title']}", 0, 1, 'C')
            
            pdf.set_font('Arial', 'B', 12)
            pdf.ln(20)
            pdf.cell(0, 10, 'Awarded on: May 5, 2026', 0, 1, 'C')
            
            return pdf.output(dest='S').encode('latin-1')

        # PDF download button
        pdf_data = create_pdf()
        st.download_button(
            label="⬇️ Download Certificate as PDF",
            data=pdf_data,
            file_name=f"Certificate_{st.session_state.user_id}.pdf",
            mime="application/pdf",
            use_container_width=True
        )

# Footer
st.markdown("---")
st.markdown("<p style='text-align: center; opacity: 0.6;'>LMS Final Project Submission | 2026</p>", unsafe_allow_html=True)

     # --- INITIALIZE SESSION STATE ---
if 'quiz_active' not in st.session_state:
    st.session_state.quiz_active = False