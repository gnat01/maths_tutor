from __future__ import annotations

import streamlit as st

from lib.content import get_problem
from lib.db import init_db, save_progress, submitted_for_review
from lib.state import require_login


st.set_page_config(page_title="Review Queue", page_icon="📝", layout="wide")
init_db()
if not require_login():
    st.warning("Login from Home first.")
    st.stop()

user = st.session_state.user
if user["role"] not in {"parent", "test"}:
    st.error("Only the parent or test profile can review explanation problems.")
    st.stop()

st.title("Review Queue")
st.caption("Judge reasoning like a coach, not like a university examiner.")

rows = submitted_for_review()
if not rows:
    st.success("Nothing is waiting for review.")
    st.stop()

for row in rows:
    problem = get_problem(row["problem_id"])
    if not problem:
        continue

    with st.container(border=True):
        head = st.columns([3, 2, 2])
        head[0].subheader(problem["title"])
        head[1].write(f"Student: {row['display_name']}")
        head[2].write(f"Hints used: {row['hints_used']}")

        st.markdown(f"**Prompt:** {problem['prompt']}")
        st.markdown("**Submitted reasoning:**")
        st.write(row["last_answer"] or "_No answer submitted_")

        st.markdown("**Quick rubric**")
        st.markdown(
            "- `0`: not yet solid\n"
            "- `1`: partly right idea\n"
            "- `2`: mostly right but missing a key step\n"
            "- `3`: solid reasoning for this age\n"
            "- `4`: especially clear or elegant"
        )

        review_cols = st.columns([2, 2, 2, 4])
        score = review_cols[0].selectbox(
            "Reasoning score",
            options=[0, 1, 2, 3, 4],
            index=3,
            key=f"score_{row['user_id']}_{row['problem_id']}",
        )
        needs_hints = int(row["hints_used"]) > 0
        base_points = int(problem["points"])
        earned_points = max(base_points - 5 * int(row["hints_used"]), base_points // 2) if needs_hints else base_points
        bonus_points = score * 2
        review_cols[1].metric("Base result", earned_points)
        review_cols[2].metric("Reasoning bonus", bonus_points)

        feedback = review_cols[3].text_area(
            "Coach note",
            value="",
            key=f"feedback_{row['user_id']}_{row['problem_id']}",
            height=100,
        )

        action_cols = st.columns(3)
        if action_cols[0].button("Approve", key=f"approve_{row['user_id']}_{row['problem_id']}"):
            status = "solved_with_hints" if needs_hints else "solved_cleanly"
            save_progress(
                row["user_id"],
                row["problem_id"],
                status,
                int(row["hints_used"]),
                earned_points + bonus_points,
                row["last_answer"],
                float(score),
            )
            if feedback.strip():
                st.info(f"Coach note saved for now in the UI only: {feedback.strip()}")
            st.success("Marked as reviewed and approved.")
            st.rerun()

        if action_cols[1].button("Needs Revision", key=f"revise_{row['user_id']}_{row['problem_id']}"):
            save_progress(
                row["user_id"],
                row["problem_id"],
                "needs_revision",
                int(row["hints_used"]),
                0,
                row["last_answer"],
                float(score),
            )
            if feedback.strip():
                st.info(f"Coach note saved for now in the UI only: {feedback.strip()}")
            st.warning("Marked for revision.")
            st.rerun()

        action_cols[2].caption("This is the first pass of the reasoning-review loop.")
