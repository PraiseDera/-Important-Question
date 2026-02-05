import streamlit as st

# -------------------------------
# Page config
# -------------------------------
st.set_page_config(
    page_title="Choice 💖",
    page_icon="💌",
    layout="centered"
)

# -------------------------------
# Soft transparent pink background
# -------------------------------
st.markdown(
    """
    <style>
    .stApp {
        background-color: rgba(255, 192, 203, 0.3);  /* soft transparent pink */
    }

    /* Change Streamlit success messages to pink */
    div.stAlert.stAlert-success {
        background-color: #ffb6c1;  /* light pink */
        color: #800020;             /* dark pink text */
    }
    </style>
    """,
    unsafe_allow_html=True
)

# -------------------------------
# App title
# -------------------------------
st.title("💌 Important Question")
st.subheader("Will You be my Valentine?💖💖")

# YES button
if st.button("Yes"):
    st.success("Yay You Chose Yes 💖💖💖💖💖!!!!!!!")
    st.image("https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExZTNzb3ZlY3liY3Rpc3l4cnk2bmRrY3Zjc292amgzMTFmenloenJxMSZlcD12MV9naWZzX3NlYXJjaCZjdD1n/ANjMpBvC9LeRUopsoU/giphy.gif",width=120)

st.markdown("<br>", unsafe_allow_html=True)

# -------------------------------
# UNTCHABLE NO BUTTON
# -------------------------------
st.components.v1.html(
    """
    <html>
    <head>
    <style>
        body { margin:0; overflow:hidden; }
        #container { position:relative; width:100%; height:190px; }
        #noBtn {
            position:absolute;
            padding:14px 26px;
            font-size:18px;
            border-radius:8px;
            cursor:pointer;
            left:45%;
            top:45%;
        }
    </style>
    </head>
    <body>
        <div id="container">
            <button id="noBtn">No</button>
        </div>

        <script>
            const btn = document.getElementById("noBtn");
            const container = document.getElementById("container");

            container.addEventListener("mousemove", (e) => {
                const rect = btn.getBoundingClientRect();
                const dx = Math.abs(e.clientX - rect.left);
                const dy = Math.abs(e.clientY - rect.top);

                if(dx < 140 && dy < 90) {
                    const maxX = container.clientWidth - btn.offsetWidth;
                    const maxY = container.clientHeight - btn.offsetHeight;
                    btn.style.left = Math.random() * maxX + "px";
                    btn.style.top = Math.random() * maxY + "px";
                }
            });
        </script>
    </body>
    </html>
    """,
    height=190
)

st.caption("The choice is Yours 💖")
