from __future__ import annotations

import streamlit as st

from lib.content import grouped_topics
from lib.db import init_db, progress_map
from lib.state import require_login

st.set_page_config(page_title='Topics', page_icon='📚', layout='wide')
init_db()
if not require_login():
    st.warning('Login from Home first.')
    st.stop()

st.title('Topics')
st.caption('Recommended structure, but topic freedom is preserved.')
user = st.session_state.user
progress_by_problem = progress_map(user["id"])
for topic, problems in grouped_topics().items():
    with st.container(border=True):
        st.subheader(topic.replace('_', ' ').title())
        for p in problems:
            progress = progress_by_problem.get(p["id"])
            status = progress["status"].replace("_", " ") if progress else "not started"
            cols = st.columns([4, 2, 2, 2, 2])
            cols[0].write(p['title'])
            cols[1].write(p['difficulty'])
            cols[2].write(p['problem_type'])
            cols[3].write(status)
            if cols[4].button('Open', key=f"open_{p['id']}"):
                st.session_state.selected_problem_id = p["id"]
                st.switch_page("pages/02_Problem_Arena.py")
