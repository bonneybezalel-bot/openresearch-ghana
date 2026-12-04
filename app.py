
import streamlit as st

st.set_page_config(
    page_title="OpenResearch Ghana",
    page_icon="📚",
    layout="wide"
)

st.title("📚 OpenResearch Ghana")

st.subheader("Making academic research more accessible and organised.")

st.write(
    "Welcome to OpenResearch Ghana. "
    "Our goal is to provide practical tools that support "
    "students and researchers throughout the research process."
)

st.info(
    "We are currently developing our first tool: "
    "the Literature Review Manager."
)

st.header("Research Tools")

st.markdown("""
- 📖 Literature Review Manager — Coming soon
- 💡 Research Topic Assistant — Planned
- 🧩 Research Framework Builder — Planned
- 📝 Questionnaire Builder — Planned
- 📊 Data Analysis Assistant — Planned
""")

st.divider()

st.caption("OpenResearch Ghana | An open-source research project")

import streamlit as st

st.set_page_config(
    page_title="OpenResearch Ghana",
    page_icon="📚",
    layout="wide"
)

st.sidebar.title("📚 OpenResearch Ghana")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Literature Review Manager"
    ]
)

if page == "Home":

    st.title("📚 OpenResearch Ghana")

    st.subheader(
        "Making academic research more accessible and organised."
    )

    st.write(
        "Welcome to OpenResearch Ghana. "
        "Our goal is to provide practical tools that support "
        "students and researchers throughout the research process."
    )

    st.info(
        "Our first research tool is now available: "
        "the Literature Review Manager."
    )

    st.header("Research Tools")

    st.markdown("""
    - 📖 Literature Review Manager — Available
    - 💡 Research Topic Assistant — Planned
    - 🧩 Research Framework Builder — Planned
    - 📝 Questionnaire Builder — Planned
    - 📊 Data Analysis Assistant — Planned
    """)

    st.divider()

    st.caption(
        "OpenResearch Ghana | An open-source research project"
    )

elif page == "Literature Review Manager":

    from research_tools.literature_review import *


