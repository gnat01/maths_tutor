from __future__ import annotations

import streamlit as st

from lib.content import grouped_topics
from lib.db import authenticate, create_session, init_db, leaderboard, user_stats
from lib.state import logout, require_login

st.set_page_config(page_title='Sharp Kids Math', page_icon='⭐', layout='wide')
init_db()

st.title('Learn Maths the fun way!')
st.caption('Grade 4 training ground: strong foundations, hard problems, and real credit for good thinking.')

if not require_login():
    st.subheader('Login')
    with st.form('login_form', clear_on_submit=False):
        username = st.text_input('Username')
        passcode = st.text_input('Passcode', type='password')
        submitted = st.form_submit_button('Login')
    st.info('Starter profiles: dad / 4242, s / 1111, test / 9999')
    if submitted:
        user = authenticate(username, passcode)
        if user:
            st.session_state.user = dict(user)
            token = create_session(user["id"])
            st.session_state.session_token = token
            st.query_params["session"] = token
            st.rerun()
        st.error('Invalid username or passcode.')
    st.stop()

user = st.session_state.user
col1, col2 = st.columns([5, 1])
col1.subheader(f"Welcome, {user['display_name']}")
if col2.button('Logout'):
    logout()
    st.rerun()

stats = user_stats(user['id'])
metric_cols = st.columns(4)
metric_cols[0].metric('Problems Attempted', stats['attempted'])
metric_cols[1].metric('Total Points', stats['total_points'])
metric_cols[2].metric('Clean Solves', stats['clean_solves'])
metric_cols[3].metric('Hinted Solves', stats['hinted_solves'])

status_cols = st.columns(2)
status_cols[0].metric('Awaiting Review', stats['awaiting_review'])
status_cols[1].metric('Needs Revision', stats['needs_revision'])

st.markdown('### Quest Map')
topics = grouped_topics()
for topic, problems in topics.items():
    with st.container(border=True):
        st.markdown(f'**{topic.replace("_", " ").title()}**')
        st.write(f'{len(problems)} starter problems')

st.markdown('### Leaderboard')
rows = leaderboard()
st.dataframe(
    [{'name': r['display_name'], 'role': r['role'], 'points': r['total_points']} for r in rows],
    hide_index=True,
    use_container_width=True,
)

st.markdown('### v1 Notes')
st.markdown(
    '- Streamlit + SQLite + YAML stack is live.\n'
    '- Login/profile isolation is active.\n'
    '- Problem Arena is live with hints, scoring, and progress persistence.\n'
    '- Explanation problems can now be sent for parent review.'
)
