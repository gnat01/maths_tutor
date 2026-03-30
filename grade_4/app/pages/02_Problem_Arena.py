from __future__ import annotations

import streamlit as st

from lib.ai_judge import judge_reasoning
from lib.content import evaluate_answer, get_problem, grouped_topics, problem_map, problem_neighbors
from lib.db import get_progress, init_db, progress_map, save_progress
from lib.state import require_login


st.set_page_config(page_title="Problem Arena", page_icon="🧠", layout="wide")
init_db()
if not require_login():
    st.warning("Login from Home first.")
    st.stop()

user = st.session_state.user
dad_debug = user.get("username") == "dad"
problems = problem_map()
all_ids = list(problems.keys())
progress_by_problem = progress_map(user["id"])
solved_statuses = {"solved_cleanly", "solved_with_hints"}
active_ids = [
    pid for pid in all_ids
    if pid not in progress_by_problem or progress_by_problem[pid]["status"] not in solved_statuses
]
solved_ids = [
    pid for pid in all_ids
    if pid in progress_by_problem and progress_by_problem[pid]["status"] in solved_statuses
]

selected_default = st.session_state.get("selected_problem_id")
if selected_default not in all_ids:
    selected_default = active_ids[0] if active_ids else (solved_ids[0] if solved_ids else None)

if not all_ids:
    st.info("No problems loaded yet.")
    st.stop()

st.sidebar.markdown("## Problem Queue")
queue_mode = st.sidebar.radio(
    "Show",
    options=["Active", "Solved"],
    index=0 if active_ids else 1,
    horizontal=True,
)
visible_ids = active_ids if queue_mode == "Active" else solved_ids
if not visible_ids:
    st.sidebar.info("No problems in this section yet.")
    visible_ids = active_ids or solved_ids or all_ids
elif selected_default in all_ids and selected_default not in visible_ids:
    # Keep the current problem visible after a solve so the child can actually
    # see the result before choosing to move on.
    visible_ids = [selected_default, *visible_ids]

topics = grouped_topics()
topic_names = list(topics.keys())
visible_topic_names = [
    topic for topic in topic_names
    if any(p["id"] in visible_ids for p in topics[topic])
]
if not visible_topic_names:
    visible_topic_names = topic_names
current_topic = problems[selected_default]["topic"] if selected_default in problems else visible_topic_names[0]
selected_topic = st.sidebar.selectbox(
    "Topic",
    options=visible_topic_names,
    index=visible_topic_names.index(current_topic) if current_topic in visible_topic_names else 0,
    format_func=lambda name: name.replace("_", " ").title(),
)
topic_problem_ids = [
    p["id"] for p in topics[selected_topic]
    if p["id"] in visible_ids
]
if not topic_problem_ids:
    topic_problem_ids = [p["id"] for p in topics[selected_topic]]

selected_id = st.sidebar.selectbox(
    "Problem",
    options=topic_problem_ids,
    index=topic_problem_ids.index(selected_default) if selected_default in topic_problem_ids else 0,
    format_func=lambda pid: problems[pid]["title"],
)
st.session_state.selected_problem_id = selected_id
problem = get_problem(selected_id)
progress = get_progress(user["id"], selected_id)
prev_id, next_id = problem_neighbors(selected_id)
review_by = problem.get("review_by", "auto")

if f"hints_used_{selected_id}" not in st.session_state:
    st.session_state[f"hints_used_{selected_id}"] = int(progress["hints_used"]) if progress else 0
hints_used = st.session_state[f"hints_used_{selected_id}"]

status = progress["status"] if progress else "not_started"
points_earned = progress["points_earned"] if progress else 0
wrong_attempts_key = f"wrong_attempts_{selected_id}"
if wrong_attempts_key not in st.session_state:
    st.session_state[wrong_attempts_key] = 0
feedback_key = f"feedback_{selected_id}"
if feedback_key not in st.session_state:
    st.session_state[feedback_key] = None
judge_key = f"judge_path_{selected_id}"
if judge_key not in st.session_state:
    st.session_state[judge_key] = None

st.title("Problem Arena")
st.caption(problem["topic"].replace("_", " ").title())

st.sidebar.markdown("## Progress")
side_metrics = st.sidebar.columns(2)
side_metrics[0].metric("Status", status.replace("_", " "))
side_metrics[1].metric("Points", points_earned)
side_metrics = st.sidebar.columns(2)
side_metrics[0].metric("Hints", hints_used)
side_metrics[1].metric("Base", problem["points"])
st.sidebar.caption("Hints reduce points. Explanation problems go to review.")

st.sidebar.markdown("## Navigation")
nav_side = st.sidebar.columns(2)
if nav_side[0].button("← Prev", disabled=prev_id is None, use_container_width=True):
    st.session_state.selected_problem_id = prev_id
    st.rerun()
if nav_side[1].button("Next →", disabled=next_id is None, use_container_width=True):
    st.session_state.selected_problem_id = next_id
    st.rerun()

top_cols = st.columns([4, 2, 2])
top_cols[0].subheader(problem["title"])
top_cols[1].metric("Difficulty", problem["difficulty"])
top_cols[2].metric("Problem Type", problem["problem_type"].replace("_", " ").title())

with st.container(border=True):
    st.write(problem["prompt"])
    if problem.get("reasoning_required"):
        st.caption("This problem values explanation, not just the final answer.")
    if dad_debug:
        st.caption(f"dad debug review_by: {review_by}")

feedback_state = st.session_state.get(feedback_key)
if feedback_state:
    level = feedback_state.get("level", "info")
    message = feedback_state.get("message", "")
    if level == "success":
        st.success(message)
    elif level == "error":
        st.error(message)
    elif level == "warning":
        st.warning(message)
    else:
        st.info(message)

if dad_debug and st.session_state.get(judge_key):
    st.caption(f"dad debug: {st.session_state[judge_key]}")

st.markdown("### Hints")
hint_cols = st.columns(4)
for idx, label in enumerate(["Hint 1", "Hint 2", "Hint 3"], start=1):
    if hint_cols[idx - 1].button(label, key=f"{selected_id}_hint_{idx}"):
        st.session_state[f"hints_used_{selected_id}"] = max(st.session_state[f"hints_used_{selected_id}"], idx)
        hints_used = st.session_state[f"hints_used_{selected_id}"]
        save_progress(user["id"], selected_id, "attempted", hints_used, points_earned, progress["last_answer"] if progress else None, progress["reasoning_score"] if progress else None)
        st.rerun()

if hints_used >= 1:
    st.info(problem["hint_1"])
if hints_used >= 2:
    st.info(problem["hint_2"])
if hints_used >= 3:
    st.info(problem["hint_3"])

show_solution = hints_used >= 3 and st.session_state[wrong_attempts_key] > 0
if show_solution or st.button("Show Full Solution"):
    st.warning(problem["full_solution"])

st.markdown("### Your Answer")
answer_type = problem.get("answer_type", "free_text")
last_answer = progress["last_answer"] if progress and progress["last_answer"] else ""
answer_key = f"answer_{selected_id}"
if answer_key not in st.session_state:
    st.session_state[answer_key] = last_answer
default_height = 160 if answer_type == "free_text" else None
if answer_type == "free_text":
    submitted_answer = st.text_area("Write your explanation", key=answer_key, height=default_height)
else:
    submitted_answer = st.text_input("Enter your answer", key=answer_key)

action_cols = st.columns([1, 1, 3])
if action_cols[0].button("Save Draft"):
    save_progress(
        user["id"],
        selected_id,
        status if progress else "attempted",
        hints_used,
        points_earned,
        submitted_answer,
        progress["reasoning_score"] if progress else None,
    )
    st.session_state[feedback_key] = {"level": "success", "message": "Draft saved."}
    st.session_state[judge_key] = "draft_saved"
    st.rerun()

if action_cols[1].button("Submit Answer", type="primary"):
    hints_used = st.session_state[f"hints_used_{selected_id}"]
    needs_review = problem.get("problem_type") == "explain_your_thinking" or problem.get("answer_type") == "free_text"
    if needs_review:
        is_correct, feedback = evaluate_answer(problem, submitted_answer)
        if review_by != "ai_judge" and is_correct:
            clean = hints_used == 0
            points = int(problem["points"] if clean else max(problem["points"] - 5 * hints_used, problem["points"] // 2))
            status = "solved_cleanly" if clean else "solved_with_hints"
            save_progress(user["id"], selected_id, status, hints_used, points, submitted_answer, 3.0)
            st.session_state[wrong_attempts_key] = 0
            st.session_state[feedback_key] = {"level": "success", "message": feedback}
            st.session_state[judge_key] = "deterministic_reasoning_match"
            st.balloons()
        else:
            ai_result = judge_reasoning(problem, submitted_answer)
            if ai_result["available"] and ai_result["verdict"] == "approve":
                clean = hints_used == 0
                points = int(problem["points"] if clean else max(problem["points"] - 5 * hints_used, problem["points"] // 2))
                bonus = int(ai_result["score"]) * 2
                status = "solved_cleanly" if clean else "solved_with_hints"
                save_progress(user["id"], selected_id, status, hints_used, points + bonus, submitted_answer, float(ai_result["score"]))
                st.session_state[wrong_attempts_key] = 0
                st.session_state[feedback_key] = {"level": "success", "message": ai_result["feedback"]}
                st.session_state[judge_key] = f"ai_judge_approve score={ai_result['score']}"
                st.balloons()
            elif ai_result["available"] and ai_result["verdict"] == "revise":
                st.session_state[wrong_attempts_key] += 1
                next_hint_level = min(3, hints_used + 1)
                st.session_state[f"hints_used_{selected_id}"] = next_hint_level
                save_progress(user["id"], selected_id, "needs_revision", next_hint_level, 0, submitted_answer, float(ai_result["score"]))
                st.session_state[feedback_key] = {"level": "error", "message": ai_result["feedback"]}
                st.session_state[judge_key] = f"ai_judge_revise score={ai_result['score']}"
                hint_text = problem.get(f"hint_{next_hint_level}")
                if hint_text:
                    st.session_state[feedback_key] = {"level": "error", "message": f"{ai_result['feedback']} Hint unlocked: {hint_text}"}
                elif next_hint_level >= 3:
                    st.session_state[feedback_key] = {"level": "warning", "message": f"{ai_result['feedback']} Full solution now available below."}
            else:
                score = float(ai_result["score"]) if ai_result["score"] is not None else None
                save_progress(user["id"], selected_id, "submitted_for_review", hints_used, points_earned, submitted_answer, score)
                st.session_state[judge_key] = (
                    "parent_review_fallback ai_unavailable"
                    if not ai_result["available"]
                    else f"parent_review_fallback ai_review score={ai_result['score']}"
                )
                st.session_state[feedback_key] = {
                    "level": "info",
                    "message": "Submitted for review."
                    if not ai_result["available"]
                    else f"AI judge says this is close: {ai_result['feedback']} Sent for parent review.",
                }
    else:
        is_correct, feedback = evaluate_answer(problem, submitted_answer)
        if is_correct:
            clean = hints_used == 0
            points = int(problem["points"] if clean else max(problem["points"] - 5 * hints_used, problem["points"] // 2))
            status = "solved_cleanly" if clean else "solved_with_hints"
            reasoning_score = 1.0 if problem.get("reasoning_required") else None
            save_progress(user["id"], selected_id, status, hints_used, points, submitted_answer, reasoning_score)
            st.session_state[wrong_attempts_key] = 0
            st.session_state[feedback_key] = {"level": "success", "message": feedback}
            st.session_state[judge_key] = "deterministic_numeric_match"
            st.balloons()
        else:
            st.session_state[wrong_attempts_key] += 1
            next_hint_level = min(3, hints_used + 1)
            st.session_state[f"hints_used_{selected_id}"] = next_hint_level
            hint_text = problem.get(f"hint_{next_hint_level}")
            save_progress(
                user["id"],
                selected_id,
                "attempted",
                next_hint_level,
                points_earned,
                submitted_answer,
                progress["reasoning_score"] if progress else None,
            )
            st.session_state[judge_key] = "deterministic_numeric_miss"
            if hint_text:
                st.session_state[feedback_key] = {"level": "error", "message": f"{feedback} Hint unlocked: {hint_text}"}
            else:
                st.session_state[feedback_key] = {"level": "warning", "message": f"{feedback} Full solution now available below."}
    st.rerun()

updated_progress = get_progress(user["id"], selected_id)
if updated_progress:
    st.markdown("### Progress for This Problem")
    summary_cols = st.columns(4)
    summary_cols[0].metric("Current Status", updated_progress["status"].replace("_", " "))
    summary_cols[1].metric("Points Earned", updated_progress["points_earned"])
    summary_cols[2].metric("Hints Used", updated_progress["hints_used"])
    summary_cols[3].metric("Reasoning Score", "-" if updated_progress["reasoning_score"] is None else f"{updated_progress['reasoning_score']:.1f}")
