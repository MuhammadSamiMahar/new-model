
import uuid
import streamlit as st
import pandas as pd
from google.genai import errors, types
from model import ask

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Smart Power Advisor",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# PREMIUM DESIGN SYSTEM
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #080F1A;
    --surface: #111D2C;
    --surface2: #172638;
    --green: #16C784;
    --cyan: #35D8E8;
    --text: #F0F5FA;
    --muted: #8B9BAE;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(ellipse at 10% 0%, #12372D 0%, transparent 35%),
        radial-gradient(ellipse at 95% 10%, #102C43 0%, transparent 32%),
        var(--bg);
    color: var(--text);
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

section[data-testid="stSidebar"] {
    background: #0B1522;
    border-right: 1px solid #203044;
}

section[data-testid="stSidebar"] > div {
    padding-top: 2rem;
}

.brand {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 8px 0 25px;
}

.brand-icon {
    background: linear-gradient(135deg,#16C784,#35D8E8);
    color: #06131A;
    width: 45px;
    height: 45px;
    border-radius: 14px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 25px;
    font-weight: 800;
}

.brand-name {
    font-size: 17px;
    font-weight: 800;
    color: white;
}

.brand-sub {
    color: #8294A9;
    font-size: 10px;
    letter-spacing: 2px;
}

.eyebrow {
    color: var(--green);
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.page-title {
    font-size: clamp(27px, 3vw, 37px);
    font-weight: 800;
    letter-spacing: -1.5px;
    color: #F4F8FC;
    margin: 5px 0;
}

.page-subtitle {
    color: #91A2B5;
    font-size: 13px;
}

.hero {
    background: linear-gradient(110deg,#123B32,#10584C 65%,#123E50);
    border: 1px solid #28735D;
    border-radius: 22px;
    padding: 30px;
    margin: 18px 0 25px;
    position: relative;
    overflow: hidden;
}

.hero h2 {
    color: white;
    font-size: 27px;
    font-weight: 800;
    margin: 0 0 8px;
}

.hero p {
    color: #C0E7D8;
    font-size: 13px;
    margin: 0;
}

.hero-tag {
    display: inline-block;
    color: #8FFFD1;
    background: #0B332C;
    border: 1px solid #23745B;
    padding: 6px 12px;
    border-radius: 30px;
    font-size: 10px;
    margin-bottom: 14px;
}

.metric-card {
    background: linear-gradient(145deg,#172638,#101C2A);
    border: 1px solid #26394D;
    border-radius: 17px;
    padding: 19px;
    min-height: 145px;
    transition: 0.2s;
}

.metric-card:hover {
    border-color: #16C784;
    transform: translateY(-3px);
}

.metric-label {
    color: #91A4B8;
    font-size: 12px;
    font-weight: 600;
}

.metric-value {
    color: #F5F9FC;
    font-size: 28px;
    font-weight: 800;
    margin: 12px 0 7px;
    letter-spacing: -1px;
}

.metric-foot {
    color: #16C784;
    font-size: 11px;
}

.panel {
    background: #111D2C;
    border: 1px solid #26384B;
    border-radius: 18px;
    padding: 20px;
    margin-bottom: 15px;
}

.panel-title {
    font-size: 16px;
    font-weight: 700;
    color: #F1F6FA;
    margin-bottom: 5px;
}

.panel-sub {
    font-size: 11px;
    color: #8496AA;
}

.section-title {
    color: #F2F6FA;
    font-size: 19px;
    font-weight: 800;
    margin: 22px 0 13px;
}

.feature-card {
    background: linear-gradient(145deg,#172638,#101C2A);
    border: 1px solid #283B50;
    border-radius: 17px;
    padding: 20px;
    min-height: 145px;
}

.feature-icon {
    font-size: 25px;
    margin-bottom: 13px;
}

.feature-name {
    font-size: 14px;
    font-weight: 700;
    color: white;
}

.feature-desc {
    font-size: 11px;
    color: #92A3B6;
    margin-top: 7px;
}

.status-dot {
    color: #16C784;
    font-size: 11px;
}

[data-testid="stChatMessage"] {
    background: #132235;
    border: 1px solid #2A4057;
    border-radius: 16px;
    padding: 15px;
    margin-bottom: 12px;
}

[data-testid="stChatInput"] {
    border: 1px solid #2A4558;
    border-radius: 15px;
}

.stButton > button {
    background: #17283A;
    border: 1px solid #2C4359;
    color: #E8F1F8;
    border-radius: 11px;
    min-height: 42px;
    font-weight: 600;
    transition: 0.2s;
}

.stButton > button:hover {
    background: #174A3C;
    border-color: #16C784;
    color: white;
}

.stButton > button[kind="primary"] {
    background: linear-gradient(110deg,#16A66F,#14B8A6);
    border: none;
    color: white;
}

div[data-testid="stMetric"] {
    background: #111D2C;
    border: 1px solid #26384B;
    padding: 16px;
    border-radius: 15px;
}

hr {
    border-color: #26394D;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SESSION STATE
# ==========================================

def init_state():
    defaults = {
        "page": "Overview",
        "chats": {},
        "current_chat": None,
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

    if st.session_state.current_chat is None:
        create_chat()


def create_chat():
    cid = uuid.uuid4().hex
    st.session_state.chats[cid] = {
        "title": "New conversation",
        "history": [],
        "messages": []
    }
    st.session_state.current_chat = cid


init_state()


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("""
    <div class="brand">
        <div class="brand-icon">⚡</div>
        <div>
            <div class="brand-name">SMART POWER</div>
            <div class="brand-sub">ADVISOR PLATFORM</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="eyebrow">WORKSPACE</div>',
                unsafe_allow_html=True)

    pages = [
        "Overview",
        "AI Advisor",
        "Bill Analyzer",
        "Energy Usage",
        "Solar Planner",
        "Settings"
    ]

    current = st.session_state.page

    selected = st.radio(
        "Navigation",
        pages,
        index=pages.index(current),
        label_visibility="collapsed",
        format_func=lambda x: {
            "Overview": "▦  Overview",
            "AI Advisor": "✧  AI Advisor",
            "Bill Analyzer": "▤  Bill Analyzer",
            "Energy Usage": "ϟ  Energy Usage",
            "Solar Planner": "☼  Solar Planner",
            "Settings": "⚙  Settings"
        }[x]
    )

    if selected != st.session_state.page:
        st.session_state.page = selected
        st.rerun()

    st.divider()

    st.markdown('<div class="eyebrow">AI ASSISTANT</div>',
                unsafe_allow_html=True)

    if st.button("＋  New conversation", use_container_width=True):
        create_chat()
        st.session_state.page = "AI Advisor"
        st.rerun()

    for cid, chat_item in reversed(list(st.session_state.chats.items())):
        if chat_item["messages"]:
            label = "● " + chat_item["title"][:23]
            if st.button(label, key="history_" + cid,
                         use_container_width=True):
                st.session_state.current_chat = cid
                st.session_state.page = "AI Advisor"
                st.rerun()

    st.divider()

    st.markdown("""
    <div class="panel">
        <div class="status-dot">● SYSTEM ONLINE</div>
        <div style="color:#8294A9;font-size:10px;margin-top:7px">
            Smart Power Advisor V2<br>
            Gemini AI integration
        </div>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# REUSABLE COMPONENTS
# ==========================================

def header(eyebrow, title, subtitle):
    st.markdown(f"""
    <div class="eyebrow">{eyebrow}</div>
    <div class="page-title">{title}</div>
    <div class="page-subtitle">{subtitle}</div>
    """, unsafe_allow_html=True)


def metric(label, value, foot, icon):
    st.markdown(f"""
    <div class="metric-card">
        <div style="font-size:21px">{icon}</div>
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-foot">{foot}</div>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# OVERVIEW DASHBOARD
# ==========================================

def overview():

    header(
        "ENERGY INTELLIGENCE PLATFORM",
        "Your Energy Overview ⚡",
        "Monitor consumption, understand your electricity costs and make smarter energy decisions."
    )

    st.markdown("""
    <div class="hero">
        <div class="hero-tag">✦ SMART ENERGY MANAGEMENT</div>
        <h2>Take control of your electricity.</h2>
        <p>Your personal AI-powered energy management workspace.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Energy Overview</div>',
                unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)

    # Placeholder values. Replace with Firestore records later.
    with c1:
        metric("MONTHLY UNITS", "320 kWh",
               "Illustrative demo data", "⚡")

    with c2:
        metric("ESTIMATED BILL", "Rs 12,500",
               "Illustrative demo data", "💳")

    with c3:
        metric("SOLAR POTENTIAL", "5 kW",
               "Example recommendation", "☀️")

    with c4:
        metric("SAVING TARGET", "300 kWh",
               "Example monthly target", "🎯")

    st.markdown('<div class="section-title">Energy Analytics</div>',
                unsafe_allow_html=True)

    left, right = st.columns([1.7, 1])

    with left:
        st.markdown("""
        <div class="panel">
            <div class="panel-title">Monthly Consumption</div>
            <div class="panel-sub">Illustrative sample data · kWh</div>
        </div>
        """, unsafe_allow_html=True)

        df = pd.DataFrame({
            "Month": ["Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
            "Units": [280, 340, 310, 260, 295, 320]
        }).set_index("Month")

        st.line_chart(df, color="#16C784", height=250)

    with right:
        st.markdown("""
        <div class="panel">
            <div class="panel-title">Energy Insights</div>
            <div class="panel-sub">Example recommendations</div>
            <br>
            <div style="color:#16C784;font-weight:700;font-size:13px">
                ✦ Consumption monitoring
            </div>
            <p style="color:#A4B4C5;font-size:12px">
                Upload your electricity bills to start tracking usage.
            </p>
            <hr>
            <div style="color:#35D8E8;font-weight:700;font-size:13px">
                ✦ Solar planning
            </div>
            <p style="color:#A4B4C5;font-size:12px">
                Explore solar capacity and installation estimates.
            </p>
            <hr>
            <div style="color:#F5C76B;font-weight:700;font-size:13px">
                ✦ Energy optimization
            </div>
            <p style="color:#A4B4C5;font-size:12px">
                Identify opportunities to reduce electricity costs.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Quick Access</div>',
                unsafe_allow_html=True)

    features = [
        ("📄", "Bill Analyzer", "Understand your electricity bill."),
        ("✧", "AI Advisor", "Ask Gemini about electricity."),
        ("☀️", "Solar Planner", "Explore solar solutions."),
        ("ϟ", "Energy Usage", "Monitor electricity consumption.")
    ]

    cols = st.columns(4)

    for i, (icon, name, desc) in enumerate(features):
        with cols[i]:
            st.markdown(f"""
            <div class="feature-card">
                <div class="feature-icon">{icon}</div>
                <div class="feature-name">{name}</div>
                <div class="feature-desc">{desc}</div>
            </div>
            """, unsafe_allow_html=True)

            if st.button("Open →", key="feature_" + name,
                         use_container_width=True):
                target = {
                    "Bill Analyzer": "Bill Analyzer",
                    "AI Advisor": "AI Advisor",
                    "Solar Planner": "Solar Planner",
                    "Energy Usage": "Energy Usage"
                }[name]

                st.session_state.page = target
                st.rerun()

    st.caption(
        "Dashboard figures above are illustrative placeholders, "
        "not actual electricity records."
    )


# ==========================================
# AI ADVISOR
# ==========================================

def ai_advisor():

    header(
        "GEMINI POWERED INTELLIGENCE",
        "AI Energy Advisor ✧",
        "Your intelligent assistant for K-Electric bills, electricity savings and solar planning."
    )

    chat = st.session_state.chats[
        st.session_state.current_chat
    ]

    st.markdown("""
    <div class="hero">
        <div class="hero-tag">● GEMINI AI ASSISTANT</div>
        <h2>How can I help you today?</h2>
        <p>Ask questions, upload your electricity bill or explore solar solutions.</p>
    </div>
    """, unsafe_allow_html=True)

    if not chat["messages"]:

        st.markdown("### Suggested questions")

        suggestions = [
            "I used 320 units. How can I reduce my bill?",
            "What solar size do I need for 450 units?",
            "Explain protected and unprotected consumers.",
            "How much electricity does a 1.5 ton AC consume?"
        ]

        cols = st.columns(2)

        for i, question in enumerate(suggestions):
            with cols[i % 2]:
                if st.button(question, key="suggest_" + str(i),
                             use_container_width=True):
                    st.session_state.pending_question = question
                    st.rerun()

    for item in chat["messages"]:

        role, content, *attachments = item

        with st.chat_message(role):

            if role == "user" and attachments:
                for name, kind, data in attachments[0]:
                    if kind.startswith("image/"):
                        st.image(data, caption=name, width=300)
                    else:
                        st.download_button(
                            "📄 " + name,
                            data,
                            file_name=name,
                            mime=kind,
                            key=uuid.uuid4().hex
                        )

            st.markdown(content)

    pending = st.session_state.pop("pending_question", None)

    message = st.chat_input(
        "Ask about your electricity bill or solar...",
        accept_file=True,
        file_type=["jpg", "jpeg", "png", "pdf"]
    )

    if message or pending:

        files = message.files if message else []

        question = (
            pending or message.text or "Analyze this bill."
        )

        parts = [types.Part.from_text(text=question)]

        for file in files:
            parts.append(
                types.Part.from_bytes(
                    data=file.getvalue(),
                    mime_type=file.type
                )
            )

        attached = [
            (f.name, f.type, f.getvalue())
            for f in files
        ]

        try:
            with st.spinner("✧ Gemini is analyzing your request..."):

                answer, new_history = ask(
                    parts,
                    chat["history"],
                    st.secrets["GEMINI_API_KEY"]
                )

            chat["history"] = new_history

            if not chat["messages"]:
                chat["title"] = question[:30]

            chat["messages"].append(
                ("user", question, attached)
            )

            chat["messages"].append(
                ("assistant", answer)
            )

            st.rerun()

        except errors.APIError as e:

            if e.code == 429:
                st.error("Gemini API quota reached. Please try later.")
            else:
                st.error(f"Gemini API error: {e.code}")

        except Exception as e:
            st.error(f"Something went wrong: {e}")


# ==========================================
# MODULE PLACEHOLDERS
# ==========================================

def module_page(name, eyebrow, description, icon):

    header(eyebrow, name, description)

    st.markdown(f"""
    <div class="hero">
        <div class="hero-tag">MODULE WORKSPACE</div>
        <h2>{icon} {name}</h2>
        <p>This module is part of the Smart Power Advisor development roadmap.</p>
    </div>
    """, unsafe_allow_html=True)

    st.info(
        "This module's interface will be connected to Firebase "
        "and its complete business logic in the next development phase."
    )


# ==========================================
# PAGE ROUTER
# ==========================================

page = st.session_state.page

if page == "Overview":
    overview()

elif page == "AI Advisor":
    ai_advisor()

elif page == "Bill Analyzer":
    module_page(
        "Bill Analyzer",
        "ELECTRICITY INTELLIGENCE",
        "Upload and understand your K-Electric bills.",
        "📄"
    )

elif page == "Energy Usage":
    module_page(
        "Energy Usage",
        "CONSUMPTION ANALYTICS",
        "Monitor and understand your electricity consumption.",
        "⚡"
    )

elif page == "Solar Planner":
    module_page(
        "Solar Planner",
        "SOLAR INTELLIGENCE",
        "Plan your solar installation and estimate savings.",
        "☀️"
    )

elif page == "Settings":
    module_page(
        "Settings",
        "PREFERENCES",
        "Manage your application preferences.",
        "⚙️"
    )

st.divider()

st.markdown(
    "<div style='text-align:center;color:#718398;font-size:11px'>"
    "SMART POWER ADVISOR · AI ENERGY MANAGEMENT PLATFORM · V2"
    "</div>",
    unsafe_allow_html=True
)
