import streamlit as st
import requests
from streamlit_option_menu import option_menu

import base64

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Mohamed Fathy - Portfolio",
    page_icon="📊",
    layout="wide",
)

# --- PERSONAL INFO ---
NAME = "Mohamed Fathy"
ROLE = "Data Analyst | Machine Learning Engineer"
DESCRIPTION = """
Detail-oriented Data Analyst with a strong foundation in Artificial Intelligence and Machine Learning. 
Specializing in turning raw data into actionable insights through Dashboards (Streamlit/PowerBI) 
and End-to-End Machine Learning pipelines.
"""
EMAIL = "drmohamedalangr@gmail.com"
LOCATION = "New Cairo, Cairo, EGY"
GITHUB_URL = "https://github.com/mohamedalangr"
LINKEDIN_URL = "https://linkedin.com/in/mohamed-fathy-888694278"

# --- GITHUB CONFIGURATION ---
@st.cache_data(ttl=600)
def get_repos():
    url = "https://api.github.com/users/mohamedalangr/repos?sort=updated"
    response = requests.get(url)
    return response.json()

@st.cache_data(ttl=600)
def get_readme(repo_name):
    url_main = f"https://raw.githubusercontent.com/mohamedalangr/{repo_name}/main/README.md"
    resp_main = requests.get(url_main)
    
    if resp_main.status_code == 200:
        return resp_main.text
    
    url_master = f"https://raw.githubusercontent.com/mohamedalangr/{repo_name}/master/README.md"
    resp_master = requests.get(url_master)
    
    return resp_master.text if resp_master.status_code == 200 else "No README found for this project."

# --- SIDEBAR NAVIGATION ---
with st.sidebar:
    st.image("assets/profile.jpg", caption=NAME) # Replace with your actual photo
    
    selected = option_menu(
        menu_title="Navigation",
        options=["About", "Projects", "Resume", "Contact"],
        icons=["person", "code-slash", "file-text", "envelope"],
        default_index=0,
    )
    
    st.write("---")
    st.markdown(f"[GitHub Profile]({GITHUB_URL})")
    st.markdown(f"[LinkedIn Profile]({LINKEDIN_URL})")

# --- SECTIONS ---

# 1. ABOUT ME & SKILLS
if selected == "About":
    st.title(f"Hi, I'm {NAME} 👋")
    st.subheader(ROLE)
    st.write(DESCRIPTION)
    
    st.divider()
    
    st.subheader("🛠 Technical Skills")
    
    # Organized into Tabs for cleaner look
    tab1, tab2, tab3, tab4 = st.tabs(["📊 Data & ML", "💻 Programming", "🌐 Web & Soft", "🧠 Other"])
    
    with tab1:
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**Data Analysis & Visualization**")
            st.write("""
            - Data Cleaning, EDA, KPI Analysis
            - Time Series Analysis
            - Streamlit Dashboards
            - Matplotlib, Seaborn, Plotly
            """)
        with col2:
            st.markdown("**Machine Learning & AI**")
            st.write("""
            - Logistic Regression, SVM, Random Forest
            - K-Means, Hierarchical Clustering
            - PCA, Feature Selection
            - Sentiment Analysis, Predictive Analytics
            """)
            
    with tab2:
        st.markdown("**Programming Languages & Tools**")
        st.write("""
        - **Python:** Pandas, NumPy, Scikit-learn
        - **Web Scraping:** BeautifulSoup, Requests
        - **Tools:** Jupyter Notebook, Git, GitHub
        - **Software Dev:** Java (Swing GUI), Desktop Apps
        """)

    with tab3:
        st.markdown("**Web Development & DB**")
        st.write("""
        - ASP.NET
        - Web Applications
        - Database Interaction
        """)
        
    with tab4:
        st.markdown("**Soft Skills**")
        st.write("""
        - Problem Solving & Critical Thinking
        - Documentation
        - Collaboration
        - Version Control
        """)

# 2. PROJECTS (Live from GitHub)
elif selected == "Projects":
    st.title("👨‍💻 Project Explorer")
    st.write("Select a project to view its details directly from my GitHub.")
    
    repos = get_repos()
    
    if isinstance(repos, list):
        # Filtering to ensure we don't crash on bad data
        repo_names = [repo["name"] for repo in repos if isinstance(repo, dict) and "name" in repo]
        
        if repo_names:
            selected_repo = st.selectbox("Choose a project:", repo_names)
            
            # Find the full data for the selected repo
            repo_data = next((r for r in repos if r["name"] == selected_repo), None)
            
            if repo_data:
                st.markdown(f"### [{selected_repo}]({repo_data['html_url']})")
                st.write(repo_data.get('description', 'No description available.'))
                st.write(f"⭐ Stars: {repo_data.get('stargazers_count', 0)}")
                st.divider()
                st.markdown(get_readme(selected_repo))
        else:
            st.warning("No repositories found.")
    else:
        st.error("Error loading repositories from GitHub. API limit might be reached.")

# 3. RESUME
# 3. RESUME
elif selected == "Resume":
    st.title("📄 Resume")

    # 1. Load the PDF file
    pdf_path = "resume.pdf" # Ensure this matches your file name
    
    try:
        with open(pdf_path, "rb") as f:
            base64_pdf = base64.b64encode(f.read()).decode('utf-8')

        # 2. Embed the PDF Viewer using HTML
        # This creates a scrollable PDF view right in the page
        pdf_display = f'<iframe src="data:application/pdf;base64,{base64_pdf}" width="100%" height="800" type="application/pdf"></iframe>'
        
        # 3. Display the Viewer
        st.markdown(pdf_display, unsafe_allow_html=True)

        st.divider()

        # 4. Add the Download Button (Below the viewer)
        with open(pdf_path, "rb") as pdf_file:
            st.download_button(
                label="📥 Download Resume PDF",
                data=pdf_file,
                file_name="Mohamed_Fathy_Resume.pdf",
                mime="application/pdf"
            )

    except FileNotFoundError:
        st.error("⚠️ File 'resume.pdf' not found. Please put your resume file in the same folder as app.py.")

# 4. CONTACT
elif selected == "Contact":
    st.title("📬 Get in Touch")
    st.write(f"📧 **Email:** {EMAIL}")
    st.write(f"📍 **Location:** {LOCATION}")
    st.write(f"📱 **Phone:** +20 100 429 8620")
    st.write(f"🔗 [LinkedIn Profile]({LINKEDIN_URL})")



    # --- CSS STYLES ---
st.markdown("""
    <style>
        /* This targets all images in the sidebar */
        [data-testid="stSidebar"] img {
            border-radius: 50%;
            object-fit: cover; /* Keeps aspect ratio so it doesn't squish */
            width: 180px;      /* Set specific width */
            height: 180px;     /* Set same height to make it a perfect circle */
            display: block;
            margin-left: auto;
            margin-right: auto;
        }
    </style>
    """, unsafe_allow_html=True)