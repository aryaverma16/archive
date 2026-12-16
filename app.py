
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="The Archive",
    page_icon="💗",
    layout="wide"
)

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #fce4ec, #fff0f5, #f8dce8);
}

h1, h2, h3 {
    color: #814b63;
}

p, label {
    color: #96677c;
}

.intro {
    background: rgba(255, 255, 255, 0.72);
    border: 1px solid white;
    border-radius: 28px;
    padding: 55px 25px;
    text-align: center;
    margin-top: 40px;
    margin-bottom: 35px;
}

.intro h1 {
    font-size: 55px;
    color: #75465c;
}

.intro h3 {
    font-size: 25px;
    color: #a46d85;
}

.intro p {
    font-size: 17px;
}

.memory-card {
    background: rgba(255, 255, 255, 0.7);
    border: 1px solid white;
    border-radius: 18px;
    padding: 22px;
    margin: 18px 0;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HOMEPAGE ----------------

st.markdown("""
<div class="intro">
    <div style="font-size: 35px;">♡　✧　♡</div>
    <h1>The Archive</h1>
    <h3>Our little corner.</h3>
    <p>Some good memories. Some questionable decisions. All ours.</p>
    <div style="font-size: 25px;">✧　♡　✧</div>
</div>
""", unsafe_allow_html=True)


# ---------------- MEMORY STORAGE ----------------

if "memories" not in st.session_state:
    st.session_state.memories = []


# ---------------- ADD MEMORY FORM ----------------

st.divider()

st.subheader("Our memories")
st.write("A few things worth remembering.")

with st.form("memory_form"):

    title = st.text_input(
        "Memory title",
        placeholder="Give this memory a title"
    )

    description = st.text_area(
        "What happened?",
        placeholder="Write a little about this moment..."
    )

    memory_date = st.date_input("Date")

    happiness = st.slider(
        "How happy was this moment?",
        min_value=1,
        max_value=10,
        value=8
    )

    submitted = st.form_submit_button("Save memory")

    if submitted:
        if title.strip() and description.strip():

            memory = {
                "title": title,
                "description": description,
                "date": memory_date,
                "happiness": happiness
            }

            st.session_state.memories.append(memory)

            st.success("Memory saved!")

        else:
            st.warning("Please enter a title and description.")


# ---------------- DISPLAY MEMORIES ----------------

st.divider()
st.subheader("Saved memories")

if st.session_state.memories:

    for memory in reversed(st.session_state.memories):

        st.markdown(
            f"""
            <div class="memory-card">
                <h3>{memory['title']}</h3>
                <p>{memory['description']}</p>
                <p><b>Date:</b> {memory['date']}</p>
                <p><b>Happiness:</b> {"❤️" * memory['happiness']}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

else:
    st.info("No memories saved yet. Add your first one above!")


# ---------------- STATISTICS ----------------

st.divider()
st.subheader("Our statistics")

if st.session_state.memories:

    ratings = np.array([
        memory["happiness"]
        for memory in st.session_state.memories
    ])

    col1, col2, col3 = st.columns(3)

    col1.metric("Memories", len(ratings))
    col2.metric("Average happiness", round(np.mean(ratings), 1))
    col3.metric("Highest rating", np.max(ratings))


    # ---------------- HAPPINESS CHART ----------------

    st.divider()
    st.subheader("Happiness over time")

    dates = [
        memory["date"]
        for memory in st.session_state.memories
    ]

    fig, ax = plt.subplots(figsize=(10, 5))

    ax.plot(
        dates,
        ratings,
        marker="o",
        linewidth=2
    )

    ax.set_title("Our Happiness Timeline")
    ax.set_xlabel("Date")
    ax.set_ylabel("Happiness (1-10)")
    ax.set_ylim(0, 10)

    plt.xticks(rotation=45)
    fig.tight_layout()

    st.pyplot(fig)

else:
    st.write("Your statistics will appear once you save some memories.")


# ---------------- ENDING ----------------

st.divider()

st.markdown(
    "<p style='text-align:center;'>Made with ♡</p>",
    unsafe_allow_html=True
)

