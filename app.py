import streamlit as st
from PIL import Image

# ------------------------------
# Basic Page Config
# ------------------------------
st.set_page_config(
    page_title="Sushil Kumar | AI Portfolio",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ------------------------------
# Custom CSS Styling
# ------------------------------
st.markdown("""
    <style>
        /* Import Google Fonts */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
        
        /* Global Styles */
        .main {
            font-family: 'Inter', sans-serif;
        }
        
        /* Hide Streamlit default elements */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        
        /* Hero Section */
        .hero-container {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 3rem 2rem;
            border-radius: 20px;
            margin-bottom: 3rem;
            box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
        }
        
        .hero-title {
            color: white;
            font-size: 3.5rem;
            font-weight: 800;
            margin-bottom: 0.5rem;
            text-align: center;
        }
        
        .hero-subtitle {
            color: rgba(255, 255, 255, 0.95);
            font-size: 1.5rem;
            font-weight: 500;
            text-align: center;
            margin-bottom: 1rem;
        }
        
        .hero-description {
            color: rgba(255, 255, 255, 0.9);
            font-size: 1.1rem;
            text-align: center;
            line-height: 1.8;
            max-width: 800px;
            margin: 0 auto;
        }
        
        /* Profile Image Styling */
        .profile-container {
            display: flex;
            justify-content: center;
            margin: 2rem 0;
        }
        
        .profile-image {
            border-radius: 50%;
            border: 5px solid white;
            box-shadow: 0 8px 20px rgba(0, 0, 0, 0.2);
        }
        
        /* Social Links */
        .social-links {
            display: flex;
            justify-content: center;
            gap: 2rem;
            margin: 2rem 0;
            flex-wrap: wrap;
        }
        
        .social-link {
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
            padding: 0.75rem 1.5rem;
            background: white;
            color: #667eea;
            text-decoration: none;
            border-radius: 50px;
            font-weight: 600;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.2);
        }
        
        .social-link:hover {
            transform: translateY(-3px);
            box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
            background: #667eea;
            color: white;
        }
        
        /* Section Headers */
        .section-header {
            font-size: 2.5rem;
            font-weight: 700;
            color: #2d3748;
            margin: 3rem 0 2rem 0;
            text-align: center;
            position: relative;
            padding-bottom: 1rem;
        }
        
        .section-header::after {
            content: '';
            position: absolute;
            bottom: 0;
            left: 50%;
            transform: translateX(-50%);
            width: 80px;
            height: 4px;
            background: linear-gradient(90deg, #667eea, #764ba2);
            border-radius: 2px;
        }
        
        /* Project Cards */
        .project-card {
            background: white;
            padding: 2rem;
            border-radius: 15px;
            margin-bottom: 1.5rem;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
            transition: all 0.3s ease;
            border-left: 4px solid #667eea;
        }
        
        .project-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 8px 25px rgba(102, 126, 234, 0.2);
        }
        
        .project-title {
            font-size: 1.4rem;
            font-weight: 700;
            color: #2d3748;
            margin-bottom: 0.5rem;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }
        
        .project-description {
            color: #4a5568;
            font-size: 1rem;
            line-height: 1.7;
            margin-top: 0.5rem;
        }
        
        /* Blog Cards */
        .blog-card {
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            padding: 1.5rem;
            border-radius: 12px;
            margin-bottom: 1rem;
            transition: all 0.3s ease;
        }
        
        .blog-card:hover {
            transform: translateX(10px);
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
        }
        
        .blog-title {
            font-size: 1.2rem;
            font-weight: 600;
            color: #2d3748;
            font-style: italic;
        }
        
        /* Info Box */
        .info-box {
            background: linear-gradient(135deg, #ffeaa7 0%, #fdcb6e 100%);
            padding: 1.5rem;
            border-radius: 12px;
            border-left: 4px solid #f39c12;
            margin: 2rem 0;
        }
        
        /* Footer */
        .footer {
            text-align: center;
            padding: 2rem;
            color: #718096;
            font-size: 0.9rem;
            margin-top: 4rem;
        }
        
        /* Responsive */
        @media (max-width: 768px) {
            .hero-title {
                font-size: 2.5rem;
            }
            .hero-subtitle {
                font-size: 1.2rem;
            }
        }
    </style>
""", unsafe_allow_html=True)

# ------------------------------
# Hero Section
# ------------------------------
st.markdown("""
    <div class="hero-container">
        <div class="hero-title">👋 Hi, I'm Sushil Kumar</div>
        <div class="hero-subtitle">AI / ML Engineer | GenAI | RAG | Agentic Systems</div>
        <div class="hero-description">
            Welcome to my personal AI/ML portfolio!<br>
            I love building <strong>intelligent systems</strong> — from <strong>RAG pipelines</strong> to <strong>AI agents</strong> and <strong>computer vision models</strong>.<br>
            This site showcases my projects, blogs, and experiments in the field of <strong>Generative AI</strong>.
        </div>
    </div>
""", unsafe_allow_html=True)

# ------------------------------
# Profile Image (Optional)
# ------------------------------
st.markdown('<div class="profile-container">', unsafe_allow_html=True)
try:
    image = Image.open("profile.jpg")
    st.image(image, width=200, use_container_width=False)
    st.markdown("""
        <style>
            .profile-container img {
                border-radius: 50% !important;
                border: 5px solid white !important;
                box-shadow: 0 8px 20px rgba(0, 0, 0, 0.2) !important;
            }
        </style>
    """, unsafe_allow_html=True)
except FileNotFoundError:
    st.info("🖼️ Add a profile picture named `profile.jpg` to display it here.")
st.markdown('</div>', unsafe_allow_html=True)

# ------------------------------
# Social Links
# ------------------------------
st.markdown("""
    <div class="social-links">
        <a href="https://github.com/sushilparjapat" target="_blank" class="social-link">💻 GitHub</a>
        <a href="https://www.linkedin.com/in/sushil1996/" target="_blank" class="social-link">💼 LinkedIn</a>
        <a href="mailto:sushil.ppt202@gmail.com" class="social-link">📧 Email</a>
    </div>
""", unsafe_allow_html=True)

# ------------------------------
# Featured Projects
# ------------------------------
st.markdown('<div class="section-header">🚀 Featured Projects</div>', unsafe_allow_html=True)

projects = [
    {
        "icon": "🧠",
        "title": "Multi-MCP Proxy for Agentic AI Systems",
        "description": "Unified proxy server supporting Streamable HTTP for multiple MCPs (Postgres, Qdrant, Kafka)."
    },
    {
        "icon": "🤖",
        "title": "RAG Medical QA System",
        "description": "Fine-tuned LLaMA2 for medical domain Q&A with 25% accuracy boost."
    },
    {
        "icon": "🌍",
        "title": "AI Travel Recommendation System",
        "description": "Built with Gemini LLM + Voyagenius API for intelligent travel planning."
    },
    {
        "icon": "📸",
        "title": "YOLOv8 Object Detection",
        "description": "Semiconductor component detection achieving 69.6% mAP."
    }
]

for project in projects:
    st.markdown(f"""
        <div class="project-card">
            <div class="project-title">
                <span>{project['icon']}</span>
                <span>{project['title']}</span>
            </div>
            <div class="project-description">{project['description']}</div>
        </div>
    """, unsafe_allow_html=True)

# ------------------------------
# Blog Section
# ------------------------------
st.markdown('<div class="section-header">📝 Latest Blog Topics</div>', unsafe_allow_html=True)

blogs = [
    "Understanding RAG (Retrieval-Augmented Generation) in Simple Terms",
    "Building Agentic Systems with LangGraph and GPT-4o",
    "Fine-Tuning LLaMA2 for Domain-Specific Applications"
]

for blog in blogs:
    st.markdown(f"""
        <div class="blog-card">
            <div class="blog-title">• {blog}</div>
        </div>
    """, unsafe_allow_html=True)

st.markdown("""
    <div class="info-box">
        <strong>💡 More blogs coming soon!</strong> I'm currently learning AWS & deploying AI agents on cloud platforms.
    </div>
""", unsafe_allow_html=True)

# ------------------------------
# Footer
# ------------------------------
st.markdown("""
    <div class="footer">
        © 2025 Sushil Kumar | Built with ❤️ using Streamlit
    </div>
""", unsafe_allow_html=True)
