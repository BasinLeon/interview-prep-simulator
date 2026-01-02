"""
BASIN::NEXUS Interview Prep Simulator
Practice behavioral and case interviews with AI-powered scenarios.
"""

import streamlit as st
from datetime import datetime
import random
import json

# Page config
st.set_page_config(
    page_title="Interview Prep | BASIN::NEXUS",
    page_icon="🎤",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Premium dark theme CSS - Commercial Grade
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&display=swap');
    
    :root {
        --bg-dark: #0a0a0f;
        --bg-card: #12121a;
        --accent-purple: #8b5cf6;
        --accent-pink: #ec4899;
        --text-primary: #ffffff;
        --text-secondary: #a1a1aa;
        --border-subtle: #27272a;
    }
    
    * { font-family: 'Inter', -apple-system, sans-serif; }
    
    .stApp {
        background: linear-gradient(180deg, #0a0a0f 0%, #0d0d14 100%);
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Premium Header */
    .nexus-header {
        background: linear-gradient(135deg, #12121a 0%, #1a1a24 100%);
        border: 1px solid #27272a;
        border-radius: 16px;
        padding: 2rem 2.5rem;
        margin-bottom: 1.5rem;
        position: relative;
        overflow: hidden;
    }
    
    .nexus-header::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: linear-gradient(90deg, #8b5cf6, #ec4899, #f59e0b);
    }
    
    .nexus-logo {
        display: flex;
        align-items: center;
        gap: 12px;
        margin-bottom: 0.75rem;
    }
    
    .nexus-logo-icon {
        width: 44px;
        height: 44px;
        background: linear-gradient(135deg, #8b5cf6 0%, #ec4899 100%);
        border-radius: 12px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.5rem;
    }
    
    .nexus-logo-text {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.9rem;
        color: #a1a1aa;
        letter-spacing: 2px;
    }
    
    .nexus-title {
        font-size: 2.25rem;
        font-weight: 700;
        color: #ffffff;
        margin: 0;
        line-height: 1.2;
    }
    
    .nexus-subtitle {
        font-size: 1rem;
        color: #a1a1aa;
        margin-top: 0.5rem;
    }
    
    .version-badge {
        position: absolute;
        top: 1.5rem;
        right: 1.5rem;
        background: rgba(139, 92, 246, 0.15);
        color: #8b5cf6;
        padding: 0.35rem 0.75rem;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        font-family: 'JetBrains Mono', monospace;
        border: 1px solid rgba(139, 92, 246, 0.3);
    }
    
    /* Metrics Grid */
    .metrics-row {
        display: flex;
        gap: 1rem;
        margin-bottom: 1.5rem;
    }
    
    .metric-card {
        flex: 1;
        background: linear-gradient(135deg, #12121a 0%, #1a1a24 100%);
        border: 1px solid #27272a;
        border-radius: 12px;
        padding: 1.25rem;
        text-align: center;
        position: relative;
        overflow: hidden;
    }
    
    .metric-card::after {
        content: '';
        position: absolute;
        bottom: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: linear-gradient(90deg, #8b5cf6 0%, #ec4899 100%);
    }
    
    .metric-value {
        font-size: 1.75rem;
        font-weight: 700;
        color: #ffffff;
        font-family: 'JetBrains Mono', monospace;
    }
    
    .metric-label {
        font-size: 0.75rem;
        color: #71717a;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-top: 0.25rem;
    }
    
    /* Question card - enhanced */
    .question-card {
        background: linear-gradient(135deg, rgba(139, 92, 246, 0.12) 0%, rgba(236, 72, 153, 0.08) 100%);
        border: 1px solid rgba(139, 92, 246, 0.25);
        border-radius: 16px;
        padding: 2rem;
        margin: 1.5rem 0;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
    }
    
    .question-category {
        color: #8b5cf6;
        font-size: 0.8rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 0.75rem;
    }
    
    .question-text {
        color: #e2e8f0;
        font-size: 1.25rem;
        font-weight: 500;
        line-height: 1.6;
    }
    
    /* STAR framework */
    .star-section {
        background: rgba(0, 0, 0, 0.3);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 12px;
        padding: 1.25rem;
        margin: 0.5rem 0;
    }
    
    .star-letter {
        background: linear-gradient(135deg, #8b5cf6 0%, #ec4899 100%);
        color: white;
        width: 36px;
        height: 36px;
        border-radius: 50%;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-weight: 700;
        margin-right: 1rem;
    }
    
    .star-label {
        color: #a0aec0;
        font-size: 0.9rem;
    }
    
    /* Feedback - enhanced */
    .feedback-card {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.12) 0%, rgba(16, 185, 129, 0.05) 100%);
        border: 1px solid rgba(16, 185, 129, 0.25);
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 4px 16px rgba(0, 0, 0, 0.2);
    }
    
    .feedback-title {
        color: #10b981;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }
    
    /* Timer - enhanced */
    .timer {
        background: linear-gradient(135deg, #12121a 0%, #1a1a24 100%);
        border: 2px solid #8b5cf6;
        border-radius: 12px;
        padding: 1rem 2rem;
        text-align: center;
        margin: 1rem 0;
        box-shadow: 0 4px 20px rgba(139, 92, 246, 0.2);
    }
    
    .timer-value {
        color: #8b5cf6;
        font-size: 2.5rem;
        font-weight: 700;
        font-family: 'JetBrains Mono', monospace;
    }
    
    .timer-label {
        color: #71717a;
        font-size: 0.8rem;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* Category pill */
    .category-pill {
        display: inline-block;
        background: linear-gradient(90deg, #8b5cf6 0%, #ec4899 100%);
        color: white;
        padding: 0.35rem 0.9rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 500;
        margin: 0.2rem;
    }
    
    /* Score display */
    .score-circle {
        width: 100px;
        height: 100px;
        border-radius: 50%;
        background: linear-gradient(135deg, #8b5cf6 0%, #ec4899 100%);
        display: flex;
        align-items: center;
        justify-content: center;
        margin: 0 auto;
        box-shadow: 0 8px 24px rgba(139, 92, 246, 0.3);
    }
    
    .score-value {
        color: white;
        font-size: 2rem;
        font-weight: 700;
    }
    
    /* Buttons - premium */
    .stButton > button {
        background: linear-gradient(135deg, #8b5cf6 0%, #7c3aed 100%) !important;
        color: white !important;
        border: none !important;
        padding: 0.875rem 2rem !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
        border-radius: 10px !important;
        width: 100% !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 14px rgba(139, 92, 246, 0.25) !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 25px rgba(139, 92, 246, 0.4) !important;
    }
    
    /* Tips card */
    .tips-card {
        background: rgba(139, 92, 246, 0.1);
        border-left: 4px solid #8b5cf6;
        padding: 1rem 1.25rem;
        margin: 1rem 0;
        border-radius: 0 8px 8px 0;
    }
    
    /* Footer - premium */
    .footer {
        background: linear-gradient(135deg, #12121a 0%, #1a1a24 100%);
        border: 1px solid #27272a;
        border-radius: 12px;
        padding: 1.5rem;
        text-align: center;
        margin-top: 2rem;
    }
    
    .footer a {
        color: #8b5cf6;
        text-decoration: none;
    }
    
    .footer a:hover {
        color: #ec4899;
    }
    
    /* Responsive */
    @media (max-width: 768px) {
        .metrics-row { flex-direction: column; }
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# QUESTION BANK
# ============================================================================

BEHAVIORAL_QUESTIONS = {
    "leadership": [
        {
            "question": "Tell me about a time you had to lead a team through a significant change or transformation.",
            "follow_ups": ["How did you handle resistance?", "What would you do differently?"],
            "ideal_elements": ["Vision setting", "Communication strategy", "Stakeholder management", "Measurable outcomes"],
            "time_limit": 180
        },
        {
            "question": "Describe a situation where you had to make a difficult decision without all the information you needed.",
            "follow_ups": ["How did you mitigate risk?", "What was the outcome?"],
            "ideal_elements": ["Decision framework", "Risk assessment", "Bias awareness", "Learning"],
            "time_limit": 150
        },
        {
            "question": "Tell me about a time you had to influence without direct authority.",
            "follow_ups": ["Who were the key stakeholders?", "What resistance did you face?"],
            "ideal_elements": ["Stakeholder mapping", "Value proposition", "Relationship building", "Outcome"],
            "time_limit": 150
        }
    ],
    "problem_solving": [
        {
            "question": "Walk me through how you would approach a significant drop in sales pipeline.",
            "follow_ups": ["How would you prioritize?", "What data would you look at first?"],
            "ideal_elements": ["Data analysis", "Root cause", "Hypothesis testing", "Action plan"],
            "time_limit": 180
        },
        {
            "question": "Tell me about the most complex problem you've solved in your career.",
            "follow_ups": ["What made it complex?", "How did you break it down?"],
            "ideal_elements": ["Problem decomposition", "Cross-functional collaboration", "Creative solution", "Impact"],
            "time_limit": 180
        },
        {
            "question": "Describe a time when you identified a problem before it became critical.",
            "follow_ups": ["What signals did you notice?", "How did you convince others?"],
            "ideal_elements": ["Pattern recognition", "Proactive action", "Stakeholder buy-in", "Prevention"],
            "time_limit": 150
        }
    ],
    "collaboration": [
        {
            "question": "Tell me about a time you had to work with a difficult colleague or stakeholder.",
            "follow_ups": ["What made them difficult?", "How did you adapt?"],
            "ideal_elements": ["Empathy", "Communication style", "Finding common ground", "Resolution"],
            "time_limit": 150
        },
        {
            "question": "Describe a successful cross-functional project you led or contributed to.",
            "follow_ups": ["How did you align different priorities?", "What would you improve?"],
            "ideal_elements": ["Stakeholder alignment", "Communication rhythm", "Conflict resolution", "Outcome"],
            "time_limit": 180
        }
    ],
    "failure_learning": [
        {
            "question": "Tell me about your biggest professional failure and what you learned from it.",
            "follow_ups": ["What would you do differently?", "How has it changed your approach?"],
            "ideal_elements": ["Ownership", "Root cause analysis", "Specific learning", "Applied improvement"],
            "time_limit": 180
        },
        {
            "question": "Describe a time when you received critical feedback. How did you respond?",
            "follow_ups": ["Was the feedback fair?", "What changed as a result?"],
            "ideal_elements": ["Receptiveness", "Self-reflection", "Action taken", "Growth mindset"],
            "time_limit": 150
        }
    ],
    "achievement": [
        {
            "question": "What's your proudest professional achievement and why?",
            "follow_ups": ["What obstacles did you overcome?", "Who helped you?"],
            "ideal_elements": ["Quantified impact", "Challenge overcome", "Team acknowledgment", "Personal growth"],
            "time_limit": 180
        },
        {
            "question": "Tell me about a time you exceeded expectations.",
            "follow_ups": ["How did you know you exceeded them?", "What enabled that performance?"],
            "ideal_elements": ["Clear baseline", "Actions taken", "Measurable outcome", "Repeatability"],
            "time_limit": 150
        }
    ]
}

CASE_QUESTIONS = {
    "gtm_strategy": [
        {
            "question": "You're the new Head of Sales at a B2B SaaS company. Revenue has plateaued at $10M ARR for 18 months. Walk me through your 90-day plan.",
            "framework": "Diagnose → Prioritize → Execute",
            "key_areas": ["Pipeline analysis", "Win/loss review", "Team assessment", "Process audit", "Quick wins vs. structural changes"],
            "time_limit": 300
        },
        {
            "question": "Your company is launching a new product into an adjacent market. How would you structure the go-to-market strategy?",
            "framework": "Market → ICP → Messaging → Channels → Metrics",
            "key_areas": ["Market sizing", "Competitive landscape", "ICP definition", "Channel strategy", "Success metrics"],
            "time_limit": 300
        }
    ],
    "market_entry": [
        {
            "question": "A Series B startup wants to expand from the US to Europe. What factors would you consider and how would you prioritize markets?",
            "framework": "Opportunity → Fit → Execution",
            "key_areas": ["Market size", "Competitive dynamics", "Regulatory environment", "Team/resources", "Go-to-market approach"],
            "time_limit": 300
        }
    ],
    "pricing": [
        {
            "question": "Your product is priced at $500/month per user. A major enterprise prospect wants an 80% discount for a 3-year deal. How do you approach this?",
            "framework": "Value → Negotiation → Structuring",
            "key_areas": ["Value articulation", "Deal structure", "Precedent concerns", "Alternative concessions", "Walk-away point"],
            "time_limit": 240
        }
    ],
    "crisis": [
        {
            "question": "You wake up to find your biggest customer (30% of revenue) has posted publicly that they're canceling. What do you do in the first 24 hours?",
            "framework": "Triage → Communication → Action",
            "key_areas": ["Information gathering", "Internal alignment", "Customer outreach", "Public response", "Root cause"],
            "time_limit": 240
        }
    ]
}

# ============================================================================
# SAMPLE ANSWERS (for Leon's context)
# ============================================================================

LEON_EXAMPLES = {
    "leadership_change": """
**Situation:** At Sendoso, I was brought in to transform the SDR function from manual, spray-and-pray outreach to a signal-based approach.

**Task:** I needed to convince a team of 15 SDRs and their managers to completely change how they prospected — from activity metrics to quality metrics.

**Action:** 
1. Started with data — showed conversion rates were 2% on volume approach vs. 12% on signal-based
2. Built a simple proof-of-concept tool that surfaced buying signals from intent data
3. Ran a 30-day pilot with 3 volunteers, tracked everything
4. Used the results to get buy-in from the full team

**Result:** 
- Team adopted the new approach within 60 days
- Pipeline quality improved 3x (measured by conversion to opportunity)
- SDR satisfaction increased — they felt like strategists, not dialers
""",
    "problem_solving_pipeline": """
**Framework:** I'd approach this systematically:

**1. Diagnose (Week 1-2):**
- Pipeline velocity analysis: Where are deals stalling?
- Win/loss interviews: What's changed?
- Lead source analysis: Which channels degraded?
- Rep-level breakdown: Is it systemic or concentrated?

**2. Prioritize (Week 2-3):**
- Quick wins: What can we fix immediately? (usually messaging, qualification criteria)
- Structural issues: What needs longer-term investment? (usually process, tools, talent)

**3. Execute (Week 3-4+):**
- For quick wins: A/B test new messaging, tighten ICP definition
- For structural: Build business case, get leadership buy-in

**What I've actually done:**
At a previous role, pipeline dropped 40% in Q3. Root cause was a competitor's new pricing. Solution: repositioned on value, not price. Built ROI calculator tool. Pipeline recovered in 6 weeks.
"""
}

# ============================================================================
# SESSION STATE
# ============================================================================

def init_session_state():
    if 'current_question' not in st.session_state:
        st.session_state.current_question = None
    if 'question_type' not in st.session_state:
        st.session_state.question_type = None
    if 'practice_count' not in st.session_state:
        st.session_state.practice_count = 0
    if 'show_tips' not in st.session_state:
        st.session_state.show_tips = False
    if 'user_response' not in st.session_state:
        st.session_state.user_response = ""

init_session_state()

# ============================================================================
# MAIN APP
# ============================================================================

def main():
    # Premium Header
    st.markdown("""
    <div class="nexus-header">
        <div class="version-badge">v2.0</div>
        <div class="nexus-logo">
            <div class="nexus-logo-icon">🎤</div>
            <span class="nexus-logo-text">BASIN :: NEXUS</span>
        </div>
        <h1 class="nexus-title">Interview Prep Simulator</h1>
        <p class="nexus-subtitle">Master behavioral & case interviews • STAR framework practice</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Metrics Row
    st.markdown("""
    <div class="metrics-row">
        <div class="metric-card">
            <div class="metric-value">15+</div>
            <div class="metric-label">Questions</div>
        </div>
        <div class="metric-card">
            <div class="metric-value">STAR</div>
            <div class="metric-label">Framework</div>
        </div>
        <div class="metric-card">
            <div class="metric-value">3</div>
            <div class="metric-label">Modes</div>
        </div>
        <div class="metric-card">
            <div class="metric-value">2-3m</div>
            <div class="metric-label">Target Time</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.markdown("### 📊 Session Stats")
        st.metric("Questions Practiced", st.session_state.practice_count)
        
        st.markdown("---")
        st.markdown("### 🎯 Question Types")
        
        question_mode = st.radio(
            "Practice mode:",
            ["Behavioral (STAR)", "Case Study", "Rapid Fire"],
            label_visibility="collapsed"
        )
        
        if question_mode == "Behavioral (STAR)":
            category = st.selectbox(
                "Category:",
                list(BEHAVIORAL_QUESTIONS.keys()),
                format_func=lambda x: x.replace('_', ' ').title()
            )
        elif question_mode == "Case Study":
            category = st.selectbox(
                "Category:",
                list(CASE_QUESTIONS.keys()),
                format_func=lambda x: x.replace('_', ' ').title()
            )
        else:
            category = None
        
        st.markdown("---")
        st.markdown("### 📚 STAR Framework")
        st.markdown("""
        - **S**ituation: Set the context
        - **T**ask: Your responsibility
        - **A**ction: What YOU did
        - **R**esult: Quantified outcome
        """)
        
        st.markdown("---")
        st.markdown("### ⏱️ Timing Guide")
        st.markdown("""
        - Behavioral: 2-3 min
        - Case Study: 5-7 min
        - Keep responses focused
        """)
    
    # Main content
    if question_mode == "Behavioral (STAR)":
        st.markdown("### 🎯 Behavioral Interview Practice")
        
        # Category pills
        st.markdown("**Categories:**")
        for cat in BEHAVIORAL_QUESTIONS.keys():
            st.markdown(f'<span class="category-pill">{cat.replace("_", " ").title()}</span>', unsafe_allow_html=True)
        
        if st.button("🎲 New Question", use_container_width=True):
            questions = BEHAVIORAL_QUESTIONS[category]
            st.session_state.current_question = random.choice(questions)
            st.session_state.question_type = "behavioral"
            st.session_state.show_tips = False
            st.session_state.practice_count += 1
            st.rerun()
        
        if st.session_state.current_question and st.session_state.question_type == "behavioral":
            q = st.session_state.current_question
            
            st.markdown(f"""
            <div class="question-card">
                <div class="question-category">{category.replace('_', ' ')}</div>
                <div class="question-text">{q['question']}</div>
            </div>
            """, unsafe_allow_html=True)
            
            # Timer suggestion
            st.markdown(f"⏱️ **Target time:** {q['time_limit'] // 60}:{q['time_limit'] % 60:02d} minutes")
            
            # STAR structure helper
            st.markdown("### ✏️ Structure Your Answer")
            
            with st.expander("📝 STAR Framework Helper", expanded=True):
                col1, col2 = st.columns(2)
                with col1:
                    situation = st.text_area("**S**ituation — Set the context", height=100, key="star_s")
                    action = st.text_area("**A**ction — What YOU did (be specific)", height=150, key="star_a")
                with col2:
                    task = st.text_area("**T**ask — Your responsibility", height=100, key="star_t")
                    result = st.text_area("**R**esult — Quantified outcome", height=150, key="star_r")
            
            # Follow-up questions
            if q.get('follow_ups'):
                st.markdown("### 🔄 Likely Follow-Ups")
                for fu in q['follow_ups']:
                    st.markdown(f"• *{fu}*")
            
            # Tips
            if st.button("💡 Show Success Criteria"):
                st.session_state.show_tips = True
            
            if st.session_state.show_tips:
                st.markdown("""
                <div class="feedback-card">
                    <div class="feedback-title">✅ Strong Answer Includes:</div>
                </div>
                """, unsafe_allow_html=True)
                for element in q['ideal_elements']:
                    st.markdown(f"• {element}")
    
    elif question_mode == "Case Study":
        st.markdown("### 📊 Case Study Practice")
        
        if st.button("🎲 New Case", use_container_width=True):
            cases = CASE_QUESTIONS[category]
            st.session_state.current_question = random.choice(cases)
            st.session_state.question_type = "case"
            st.session_state.show_tips = False
            st.session_state.practice_count += 1
            st.rerun()
        
        if st.session_state.current_question and st.session_state.question_type == "case":
            case = st.session_state.current_question
            
            st.markdown(f"""
            <div class="question-card">
                <div class="question-category">{category.replace('_', ' ')}</div>
                <div class="question-text">{case['question']}</div>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown(f"⏱️ **Target time:** {case['time_limit'] // 60} minutes")
            
            # Framework hint
            st.info(f"**Suggested Framework:** {case['framework']}")
            
            # Answer space
            st.markdown("### ✏️ Your Approach")
            response = st.text_area(
                "Walk through your thinking:",
                height=300,
                placeholder="Start by clarifying assumptions, then structure your approach..."
            )
            
            # Key areas to cover
            if st.button("💡 Show Key Areas to Cover"):
                st.session_state.show_tips = True
            
            if st.session_state.show_tips:
                st.markdown("### ✅ Strong Answer Covers:")
                for area in case['key_areas']:
                    st.markdown(f"• {area}")
    
    elif question_mode == "Rapid Fire":
        st.markdown("### ⚡ Rapid Fire Practice")
        st.markdown("Quick questions to practice thinking on your feet.")
        
        rapid_questions = [
            "Why this company?",
            "Why are you leaving your current role?",
            "What's your biggest weakness?",
            "Where do you see yourself in 5 years?",
            "Tell me about yourself.",
            "Why should we hire you?",
            "What questions do you have for us?",
            "What's your management style?",
            "How do you handle conflict?",
            "What motivates you?"
        ]
        
        if st.button("🎲 Random Question", use_container_width=True):
            st.session_state.current_question = {"question": random.choice(rapid_questions)}
            st.session_state.question_type = "rapid"
            st.session_state.practice_count += 1
            st.rerun()
        
        if st.session_state.current_question and st.session_state.question_type == "rapid":
            st.markdown(f"""
            <div class="question-card">
                <div class="question-category">Rapid Fire</div>
                <div class="question-text">{st.session_state.current_question['question']}</div>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("⏱️ **Target:** 30-60 seconds")
            
            response = st.text_area("Your answer:", height=150)
            
            # Tips for common questions
            tips = {
                "Tell me about yourself.": "Use the Present-Past-Future formula: Current role → Relevant background → Why this opportunity",
                "What's your biggest weakness?": "Pick a real weakness, show self-awareness, and describe how you're actively improving",
                "Why should we hire you?": "3 differentiators: Skill match + Unique value + Cultural fit",
            }
            
            q_text = st.session_state.current_question['question']
            if q_text in tips:
                st.markdown(f"""
                <div class="tips-card">
                    💡 <strong>Tip:</strong> {tips[q_text]}
                </div>
                """, unsafe_allow_html=True)
    
    # Example answers (Leon's prepared stories)
    st.markdown("---")
    with st.expander("📚 Example Prepared Stories"):
        st.markdown("### Leadership & Change")
        st.markdown(LEON_EXAMPLES["leadership_change"])
        
        st.markdown("### Problem Solving")
        st.markdown(LEON_EXAMPLES["problem_solving_pipeline"])
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div class="footer">
        <strong>BASIN::NEXUS</strong> | Interview Prep Simulator<br>
        Built by <a href="https://basinleon.com">Leon Basin</a> | 
        <a href="https://github.com/BasinLeon">GitHub</a>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
