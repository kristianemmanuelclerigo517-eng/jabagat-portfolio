
import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Gabriel Paul L. Jabagat | Portfolio",
    page_icon="✦",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent
IMAGE_DIR = BASE_DIR / "images"


# ---------------- IMAGE FUNCTION ----------------

def show_image(filename, caption=None):
    image_path = IMAGE_DIR / filename

    if image_path.exists():
        st.image(
            str(image_path),
            caption=caption,
            use_container_width=True
        )
    else:
        st.markdown(
            f"""
            <div class="placeholder">
                <span>IMAGE PLACEHOLDER</span>
                <small>{filename}</small>
            </div>
            """,
            unsafe_allow_html=True
        )


# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

.stApp {
    background: #f3f0e8;
    color: #202b40;
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1180px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

header, footer, #MainMenu {
    visibility: hidden;
}

h1, h2, h3 {
    font-family: 'Space Grotesk', sans-serif;
    color: #202b40;
}

p {
    color: #626b79;
    line-height: 1.8;
    font-size: 14px;
}

.site-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 2px solid #202b40;
    padding-bottom: 17px;
    margin-bottom: 25px;
}

.site-name {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 19px;
    font-weight: 700;
    letter-spacing: -1px;
    color: #202b40;
}

.site-meta {
    font-size: 10px;
    letter-spacing: 2px;
    color: #687386;
}

.hero {
    background: #263e83;
    color: white;
    padding: 48px;
    border-radius: 4px;
    position: relative;
    overflow: hidden;
}

.hero-label {
    color: #f5bd55;
    font-size: 11px;
    letter-spacing: 3px;
    font-weight: 700;
}

.hero h1 {
    color: white;
    font-size: clamp(42px, 6vw, 76px);
    line-height: 1.05;
    margin: 18px 0;
    letter-spacing: -3px;
}

.hero p {
    color: #dce4f8;
    max-width: 620px;
    font-size: 15px;
}

.hero-mark {
    position: absolute;
    right: 35px;
    bottom: -35px;
    font-size: 170px;
    color: #ffffff;
    opacity: 0.08;
}

.section-label {
    color: #d66b3d;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-top: 48px;
    margin-bottom: 9px;
}

.section-heading {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(30px, 4vw, 45px);
    font-weight: 700;
    letter-spacing: -1.5px;
    color: #202b40;
    margin-bottom: 12px;
}

.content-card {
    background: #ffffff;
    border: 1px solid #dedbd1;
    border-radius: 5px;
    padding: 24px;
    min-height: 175px;
}

.content-card h3 {
    font-size: 22px;
    margin-top: 12px;
}

.card-tag {
    font-size: 10px;
    letter-spacing: 2px;
    font-weight: 700;
    color: #d66b3d;
}

.blue-card {
    background: #263e83;
    border-radius: 5px;
    padding: 25px;
    color: white;
    min-height: 180px;
}

.blue-card h3 {
    color: white;
    font-size: 22px;
}

.blue-card p {
    color: #dce4f8;
}

.blue-card .card-tag {
    color: #f5bd55;
}

.orange-card {
    background: #e9a36b;
    border-radius: 5px;
    padding: 25px;
    color: #202b40;
    min-height: 180px;
}

.orange-card h3 {
    color: #202b40;
    font-size: 22px;
}

.orange-card p {
    color: #493d35;
}

.placeholder {
    min-height: 220px;
    width: 100%;
    background: #e4e0d5;
    border: 1px dashed #a9a393;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    color: #263e83;
    font-size: 12px;
    letter-spacing: 2px;
}

.placeholder small {
    color: #7c7a70;
    margin-top: 8px;
    letter-spacing: 0;
}

.education-card {
    background: white;
    border-left: 5px solid #263e83;
    padding: 24px;
    margin-bottom: 20px;
    border-radius: 3px;
}

.education-card h3 {
    font-size: 23px;
    margin: 8px 0;
}

.education-tag {
    color: #d66b3d;
    font-size: 10px;
    letter-spacing: 2px;
    font-weight: 700;
}

.quote-box {
    background: #e9a36b;
    padding: 25px;
    margin-top: 30px;
    border-radius: 4px;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 20px;
    color: #202b40;
    font-weight: 600;
}

.footer {
    border-top: 2px solid #202b40;
    margin-top: 65px;
    padding-top: 20px;
    font-size: 10px;
    letter-spacing: 2px;
    color: #747b85;
}

div.stButton > button {
    background: #ffffff;
    color: #263e83;
    border: 1px solid #d6d2c8;
    border-radius: 4px;
    font-weight: 700;
    font-size: 12px;
    min-height: 42px;
}

div.stButton > button:hover {
    background: #263e83;
    color: white;
    border-color: #263e83;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown("""
<div class="site-header">
    <div class="site-name">THE CURIOSITY CLUB ✦</div>
    <div class="site-meta">GABRIEL'S PERSONAL PORTFOLIO / 2026</div>
</div>
""", unsafe_allow_html=True)


# ---------------- NAVIGATION ----------------

pages = [
    "HOME",
    "ABOUT",
    "EDUCATION",
    "MANHWA",
    "HISTORY",
    "GAMING",
    "ENGINEERING"
]

if "current_page" not in st.session_state:
    st.session_state.current_page = "HOME"

selected_page = st.radio(
    "Explore the portfolio",
    pages,
    horizontal=True,
    label_visibility="collapsed",
    key="portfolio_navigation"
)

st.session_state.current_page = selected_page

st.markdown("---")


# ==================================================
# HOME PAGE
# ==================================================

if selected_page == "HOME":

    st.markdown("""
    <div class="hero">
        <div class="hero-label">WELCOME TO MY PERSONAL SPACE</div>
        <h1>Gabriel Paul<br>L. Jabagat.</h1>
        <p>
            A student with a curiosity for stories, historical events,
            video games, and the world of engineering. This portfolio
            is a collection of the things I enjoy and the things I
            continue to learn.
        </p>
        <div class="hero-mark">✦</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-label">01 / GETTING TO KNOW ME</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-heading">A mind full of curiosity.</div>',
        unsafe_allow_html=True
    )

    left, right = st.columns([1, 1.2], gap="large")

    with left:
        show_image("profile.jpg", "Gabriel Paul L. Jabagat")

    with right:
        st.markdown("""
        <div class="content-card">
            <div class="card-tag">ABOUT THE OWNER</div>
            <h3>Hello, I'm Gabriel!</h3>
            <p>
                I enjoy exploring different interests, especially
                reading manhwa, learning about history, and playing
                video games. Each of these interests gives me a
                different way to discover new ideas and experiences.
            </p>
            <p>
                I also enjoy learning about engineering and how
                science, mathematics, and creativity can be used
                to develop useful things.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-label">02 / MY INTERESTS</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-heading">Things I enjoy.</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3, gap="medium")

    with col1:
        show_image("manhwa.jpg", "Manhwa")

        st.markdown("""
        <div class="content-card">
            <div class="card-tag">01 / STORIES</div>
            <h3>Manhwa</h3>
            <p>
                I enjoy reading manhwa and discovering different
                stories, characters, genres, and imaginative worlds.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        show_image("history.jpg", "History")

        st.markdown("""
        <div class="content-card">
            <div class="card-tag">02 / THE PAST</div>
            <h3>History</h3>
            <p>
                I like learning about historical events, civilizations,
                important people, and how the past shaped the present.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        show_image("gaming.jpg", "Video Games")

        st.markdown("""
        <div class="content-card">
            <div class="card-tag">03 / ENTERTAINMENT</div>
            <h3>Video Games</h3>
            <p>
                Playing video games lets me explore virtual worlds,
                experience challenges, and enjoy interactive stories.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="quote-box">
        "Stay curious. There is always something new to discover."
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-label">03 / BEYOND MY HOBBIES</div>',
        unsafe_allow_html=True
    )

    left, right = st.columns([1.1, 1], gap="large")

    with left:
        st.markdown("""
        <div class="blue-card">
            <div class="card-tag">ANOTHER FIELD TO EXPLORE</div>
            <h3>Engineering & Technology</h3>
            <p>
                Engineering combines knowledge and creativity
                to solve problems. I am interested in understanding
                machines, mechanical systems, and how technology
                continues to improve everyday life.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with right:
        show_image("engineering.jpg", "Engineering and Technology")


# ==================================================
# ABOUT PAGE
# ==================================================

elif selected_page == "ABOUT":

    st.markdown(
        '<div class="section-label">PROFILE / 01</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-heading">A little about Gabriel.</div>',
        unsafe_allow_html=True
    )

    left, right = st.columns([1, 1.2], gap="large")

    with left:
        show_image("profile.jpg", "Gabriel Paul L. Jabagat")

    with right:
        st.markdown("""
        <div class="content-card">
            <div class="card-tag">PERSONAL INTRODUCTION</div>
            <h3>Gabriel Paul L. Jabagat</h3>
            <p>
                I am a student who enjoys discovering new things
                and learning from different experiences. Some of
                my favorite interests include reading manhwa,
                learning history, and playing video games.
            </p>
            <p>
                I find manhwa interesting because of its storytelling
                and artwork. I also enjoy history because it gives
                me a better understanding of past events and how
                the world has changed over time.
            </p>
            <p>
                Playing video games is another activity I enjoy
                during my free time. I also appreciate learning
                about engineering, machines, and technology.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-label">MY PERSONAL INTERESTS</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="content-card">
        <h3>What keeps me interested?</h3>
        <p><b>Manhwa:</b> Reading illustrated stories and exploring different genres.</p>
        <p><b>History:</b> Learning about civilizations, historical events, and the past.</p>
        <p><b>Video Games:</b> Enjoying interactive entertainment and exploring game worlds.</p>
        <p><b>Engineering:</b> Discovering how machines, systems, and technology work.</p>
    </div>
    """, unsafe_allow_html=True)


# ==================================================
# EDUCATION PAGE
# ==================================================

elif selected_page == "EDUCATION":

    st.markdown(
        '<div class="section-label">ACADEMIC BACKGROUND / 02</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-heading">My educational journey.</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Every stage of education is an opportunity to gain knowledge, "
        "build important skills, and prepare for future goals. "
        "Here is a look at my academic background."
    )

    st.markdown("### 01 — Senior High School")

    left, right = st.columns([1, 1.2], gap="large")

    with left:
        show_image("school.jpg", "Senior High School")

    with right:
        st.markdown("""
        <div class="education-card">
            <div class="education-tag">SENIOR HIGH SCHOOL</div>
            <h3>Saint Vincent de Paul Diocesan College</h3>
            <p>
                My senior high school experience was an important
                part of my educational journey. It helped me build
                a stronger academic foundation, gain new experiences,
                and prepare for the responsibilities of college life.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### 02 — College")

    left, right = st.columns([1, 1.2], gap="large")

    with left:
        show_image("college.jpg", "College")

    with right:
        st.markdown("""
        <div class="education-card">
            <div class="education-tag">COLLEGE</div>
            <h3>North Eastern Mindanao State University (NEMSU)</h3>
            <p>
                My college journey gives me the opportunity to
                expand my knowledge, develop new abilities, and
                prepare for future professional opportunities.
                It is another important stage where I can continue
                learning, improving, and working toward my goals.
            </p>
        </div>
        """, unsafe_allow_html=True)


# ==================================================
# MANHWA PAGE
# ==================================================

elif selected_page == "MANHWA":

    st.markdown(
        '<div class="section-label">INTEREST 01 / READING</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-heading">Stories beyond the pages.</div>',
        unsafe_allow_html=True
    )

    left, right = st.columns([1.1, 1], gap="large")

    with left:
        show_image("manhwa.jpg", "Manhwa and Illustrated Stories")

    with right:
        st.markdown("""
        <div class="content-card">
            <div class="card-tag">MY READING INTEREST</div>
            <h3>The World of Manhwa</h3>
            <p>
                I like reading manhwa because of its combination
                of illustrations, storytelling, and interesting
                characters. Every story can introduce a different
                world, setting, and experience.
            </p>
            <p>
                I enjoy following the development of characters
                and discovering how each story unfolds.
                Reading manhwa is a fun way to spend my free time
                while exploring creative ideas.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-label">WHAT MAKES IT INTERESTING?</div>',
        unsafe_allow_html=True
    )

    a, b = st.columns(2)

    with a:
        st.markdown("""
        <div class="orange-card">
            <div class="card-tag">01 / CREATIVITY</div>
            <h3>Different Worlds</h3>
            <p>
                Manhwa introduces imaginative settings,
                unique concepts, and interesting adventures.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="blue-card">
            <div class="card-tag">02 / STORYTELLING</div>
            <h3>Characters & Stories</h3>
            <p>
                Interesting characters and plot developments
                make every reading experience memorable.
            </p>
        </div>
        """, unsafe_allow_html=True)


# ==================================================
# HISTORY PAGE
# ==================================================

elif selected_page == "HISTORY":

    st.markdown(
        '<div class="section-label">INTEREST 02 / LEARNING</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-heading">Exploring the past.</div>',
        unsafe_allow_html=True
    )

    left, right = st.columns([1.1, 1], gap="large")

    with left:
        show_image("history.jpg", "History and Historical Events")

    with right:
        st.markdown("""
        <div class="content-card">
            <div class="card-tag">MY INTEREST IN HISTORY</div>
            <h3>Understanding What Came Before Us</h3>
            <p>
                I enjoy learning about history because it helps
                me understand how people lived, how civilizations
                developed, and how important events influenced
                the world.
            </p>
            <p>
                Discovering historical events and the stories
                behind them gives me a better appreciation of
                different cultures, societies, and the changes
                that happened throughout time.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-label">AREAS I FIND INTERESTING</div>',
        unsafe_allow_html=True
    )

    a, b, c = st.columns(3)

    with a:
        st.markdown("""
        <div class="blue-card">
            <div class="card-tag">01</div>
            <h3>Ancient Civilizations</h3>
            <p>
                Learning about early societies, cultures,
                traditions, and achievements.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="orange-card">
            <div class="card-tag">02</div>
            <h3>Historical Events</h3>
            <p>
                Understanding important events that
                changed countries and communities.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with c:
        st.markdown("""
        <div class="content-card">
            <div class="card-tag">03</div>
            <h3>Historical Figures</h3>
            <p>
                Discovering people whose actions and
                contributions influenced history.
            </p>
        </div>
        """, unsafe_allow_html=True)


# ==================================================
# GAMING PAGE
# ==================================================

elif selected_page == "GAMING":

    st.markdown(
        '<div class="section-label">INTEREST 03 / ENTERTAINMENT</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-heading">A world of video games.</div>',
        unsafe_allow_html=True
    )

    left, right = st.columns([1.1, 1], gap="large")

    with left:
        show_image("gaming.jpg", "Video Games")

    with right:
        st.markdown("""
        <div class="content-card">
            <div class="card-tag">MY GAMING INTEREST</div>
            <h3>Playing and Exploring</h3>
            <p>
                Playing video games is one of the activities
                I enjoy during my free time. Games provide
                different experiences through their stories,
                challenges, characters, and interactive worlds.
            </p>
            <p>
                I enjoy the opportunity to explore different
                environments, complete objectives, and
                experience the creativity behind each game.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-label">WHAT I APPRECIATE ABOUT GAMING</div>',
        unsafe_allow_html=True
    )

    a, b = st.columns(2)

    with a:
        st.markdown("""
        <div class="orange-card">
            <div class="card-tag">01 / EXPLORATION</div>
            <h3>Discovering Worlds</h3>
            <p>
                Exploring different environments and
                experiencing the unique settings of games.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="blue-card">
            <div class="card-tag">02 / CHALLENGES</div>
            <h3>Learning Through Play</h3>
            <p>
                Completing objectives, solving problems,
                and finding ways to overcome challenges.
            </p>
        </div>
        """, unsafe_allow_html=True)


# ==================================================
# ENGINEERING PAGE
# ==================================================

elif selected_page == "ENGINEERING":

    st.markdown(
        '<div class="section-label">SPECIAL SECTION / SCIENCE & TECHNOLOGY</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-heading">The world of engineering.</div>',
        unsafe_allow_html=True
    )

    left, right = st.columns([1, 1.2], gap="large")

    with left:
        show_image("engineering.jpg", "Engineering and Technology")

    with right:
        st.markdown("""
        <div class="blue-card">
            <div class="card-tag">ENGINEERING NOTES</div>
            <h3>Ideas Into Real-World Solutions</h3>
            <p>
                Engineering combines mathematics, science,
                and creativity to solve practical problems.
                It contributes to the development of machines,
                structures, systems, and modern technology.
            </p>
            <p>
                Mechanical engineering focuses on designing,
                analyzing, operating, and improving machines
                and mechanical systems.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-label">MECHANICAL ENGINEERING TOPICS</div>',
        unsafe_allow_html=True
    )

    a, b = st.columns(2)

    with a:
        st.markdown("""
        <div class="content-card">
            <div class="card-tag">01 / MECHANICS</div>
            <h3>Force and Motion</h3>
            <p>
                Understanding how forces affect objects
                and how mechanical systems move and function.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="content-card">
            <div class="card-tag">02 / MACHINE DESIGN</div>
            <h3>Machines and Components</h3>
            <p>
                Learning how machine parts are designed,
                assembled, and developed for specific purposes.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="content-card">
            <div class="card-tag">03 / MATERIALS</div>
            <h3>Engineering Materials</h3>
            <p>
                Studying the properties of different materials
                and how they are used in engineering applications.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="content-card">
            <div class="card-tag">04 / INNOVATION</div>
            <h3>Problem Solving</h3>
            <p>
                Using logical thinking and creativity
                to improve designs and develop useful solutions.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="quote-box">
        Engineering is about understanding problems and
        turning ideas into practical solutions.
    </div>
    """, unsafe_allow_html=True)


# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
    THE CURIOSITY CLUB &nbsp; / &nbsp;
    GABRIEL PAUL L. JABAGAT<br><br>
    PERSONAL PORTFOLIO · NORTH EASTERN MINDANAO STATE UNIVERSITY
</div>
""", unsafe_allow_html=True)
