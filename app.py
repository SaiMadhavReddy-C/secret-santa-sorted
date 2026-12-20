import html
import streamlit as st
from santa_engine import generate_assignments, regenerate_after_dropout

st.set_page_config(
    page_title="Secret Santa, Sorted",
    page_icon="🎅",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------- STATE ----------
defaults = {
    "assignments": None,
    "participants": [],
    "exclusions": {},
    "revealed_person": None,
    "group_name": "Secret Santa",
    "budget": 1400,
    "last_dropout_summary": None,
    "draft_participants": [],
    "gift_challenge": "No challenge — surprise us!",
}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ---------- FESTIVE DESIGN ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');

:root {
    --gold: #f5c65e;
    --gold2: #ffe39a;
    --green: #082c22;
    --green2: #104333;
    --cream: #f8f4e9;
}
.stApp {
    background:
      radial-gradient(ellipse at 15% 15%, #1b5540 0%, transparent 42%),
      radial-gradient(ellipse at 85% 85%, #174b38 0%, transparent 45%),
      linear-gradient(135deg, #041c17, #0a3025 55%, #061e18);
    color: var(--cream);
    font-family: 'DM Sans', sans-serif;
}
.stApp:before {
    content: "";
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 0;
    opacity: .45;
    background-image:
      radial-gradient(3px 3px at 20px 30px, white 98%, transparent),
      radial-gradient(2px 2px at 80px 120px, white 98%, transparent),
      radial-gradient(3px 3px at 150px 70px, white 98%, transparent),
      radial-gradient(2px 2px at 220px 180px, white 98%, transparent);
    background-size: 260px 220px;
    animation: snowfall 15s linear infinite;
}
@keyframes snowfall {
    from { background-position: 0 -220px; }
    to { background-position: 0 220px; }
}
.block-container {
    max-width: 1500px;
    padding: 2rem 2rem 3rem;
}
#MainMenu, footer, header {visibility: hidden;}
h1,h2,h3 {font-family:'Playfair Display',serif !important;}
.brand {
    text-align:center;
    color:var(--gold);
    font-family:'Playfair Display',serif;
    font-size:22px;
    letter-spacing:2px;
    margin-bottom:22px;
}
.panel {
    background:linear-gradient(145deg,rgba(13,58,44,.88),rgba(4,35,27,.88));
    border:1px solid rgba(245,198,94,.42);
    border-radius:25px;
    padding:25px 23px;
    min-height:600px;
    box-shadow:0 18px 55px rgba(0,0,0,.25),inset 0 1px rgba(255,255,255,.07);
    backdrop-filter:blur(12px);
}
.welcome {
    display:flex;
    flex-direction:column;
    justify-content:space-between;
    text-align:center;
    min-height:550px;
}
.eyebrow {
    color:var(--gold);
    text-transform:uppercase;
    letter-spacing:3px;
    font-size:11px;
    font-weight:700;
}
.welcome h1 {
    color:var(--gold2);
    font-size:clamp(32px,3.2vw,49px);
    line-height:1.08;
    margin:18px 0;
}
.welcome p {color:#e5e8df;font-size:14px;}
.santa-art {
    font-size:clamp(65px,7vw,105px);
    padding:30px 0 20px;
    filter:drop-shadow(0 10px 15px rgba(0,0,0,.3));
}
.gold-rule {
    width:65%; margin:20px auto;
    border-top:1px solid rgba(245,198,94,.55);
}
.panel-title {
    color:var(--gold);
    font-family:'Playfair Display',serif;
    font-size:27px;
    text-align:center;
    margin:5px 0 5px;
}
.panel-sub {
    text-align:center;
    color:#c6d2c8;
    font-size:13px;
    margin-bottom:22px;
}
label, .stMarkdown p, .stCaption {
    color:#e7e9df !important;
}
div[data-baseweb="input"] input,
div[data-baseweb="textarea"] textarea,
div[data-baseweb="select"] > div {
    background:#0b3026 !important;
    color:#fff4d7 !important;
    border:1px solid rgba(245,198,94,.55) !important;
    border-radius:12px !important;
}
.stNumberInput button {
    color:var(--gold) !important;
}
.stButton > button, .stFormSubmitButton > button {
    background:linear-gradient(100deg,#e9ad35,#ffdc78) !important;
    color:#17291d !important;
    border:0 !important;
    border-radius:30px !important;
    min-height:46px;
    font-weight:700 !important;
    box-shadow:0 5px 18px rgba(232,174,55,.2);
}
.stButton > button:hover, .stFormSubmitButton > button:hover {
    border:0 !important;
    filter:brightness(1.08);
}
div[data-testid="stAlert"] {border-radius:12px;}
.profile-art {
    text-align:center;
    font-size:90px;
    padding:25px 0;
    background:radial-gradient(circle,#80613b 0%,#193d30 68%);
    border-radius:20px;
    margin-bottom:22px;
}
.secret-box {
    border:1px solid rgba(245,198,94,.55);
    border-radius:16px;
    background:rgba(3,27,21,.6);
    padding:18px;
    text-align:center;
    margin-top:18px;
}
.secret-box .recipient {
    color:var(--gold2);
    font-family:'Playfair Display',serif;
    font-size:30px;
    margin:8px 0;
}
.mini-note {
    font-size:12px;
    color:#b9c9bd;
    text-align:center;
    margin-top:15px;
}
.footer {
    text-align:center;
    color:#9eb3a5;
    font-size:12px;
    margin-top:28px;
}
hr {border-color:rgba(245,198,94,.2);}

.participant-row {
    display:flex;
    align-items:center;
    gap:12px;
    padding:10px 12px;
    margin:7px 0;
    border:1px solid rgba(245,198,94,.28);
    border-radius:12px;
    background:rgba(255,255,255,.045);
    animation: rosterIn .35s ease both;
    transition:transform .2s ease, background .2s ease;
}
.participant-row:hover {
    transform:translateX(4px);
    background:rgba(245,198,94,.09);
}
.participant-number {
    color:var(--gold);
    font-size:12px;
    font-weight:700;
    letter-spacing:1px;
}
.participant-name {
    color:#fff4d7;
    font-weight:600;
    flex:1;
}
.participant-sparkle {color:var(--gold);font-size:12px;}
.roster-heading {
    color:var(--gold);
    font-size:10px;
    font-weight:700;
    letter-spacing:2px;
    margin:15px 0 8px;
}
.empty-roster {
    text-align:center;
    padding:22px 10px;
    border:1px dashed rgba(245,198,94,.35);
    border-radius:14px;
    color:#c6d2c8;
    font-size:13px;
}
.rule-hint {
    color:#c6d2c8;
    font-size:11px;
    line-height:1.9;
    padding:10px 12px;
    background:rgba(255,255,255,.04);
    border-radius:10px;
}
.rule-hint b {color:var(--gold2);}
@keyframes rosterIn {
    from {opacity:0;transform:translateY(9px);}
    to {opacity:1;transform:translateY(0);}
}
.panel {
    animation: panelAppear .65s ease both;
}
@keyframes panelAppear {
    from {opacity:0;transform:translateY(12px);}
    to {opacity:1;transform:translateY(0);}
}

@media(max-width:850px) {
    .block-container {padding:1rem .7rem;}
    .panel {min-height:auto;margin-bottom:16px;}
}
</style>
""", unsafe_allow_html=True)



st.markdown("""
<style>
/* Pairing commands: readable black text on white */
.stTextArea textarea {
    background:#ffffff !important;
    color:#111111 !important;
    -webkit-text-fill-color:#111111 !important;
    caret-color:#111111 !important;
}
.stTextArea textarea::placeholder {
    color:#777777 !important;
    -webkit-text-fill-color:#777777 !important;
    opacity:1 !important;
}

/* Secret Santa reveal card */
.flip-stage {
    perspective:1100px;
    width:100%;
    max-width:460px;
    height:270px;
    margin:24px auto;
}
.flip-inner {
    position:relative;
    width:100%;
    height:100%;
    transform-style:preserve-3d;
    transition:transform .85s cubic-bezier(.2,.75,.25,1);
}
.flip-inner.flipped {
    transform:rotateY(180deg);
}
.flip-face {
    position:absolute;
    inset:0;
    display:flex;
    flex-direction:column;
    align-items:center;
    justify-content:center;
    gap:12px;
    border:2px solid rgba(245,198,94,.8);
    border-radius:24px;
    backface-visibility:hidden;
    -webkit-backface-visibility:hidden;
    box-shadow:0 18px 45px rgba(0,0,0,.3);
    text-align:center;
    padding:22px;
}
.flip-front {
    background:
      radial-gradient(circle at 50% 35%,rgba(245,198,94,.2),transparent 55%),
      linear-gradient(145deg,#14503c,#06271e);
}
.flip-back {
    transform:rotateY(180deg);
    background:
      radial-gradient(circle at 50% 30%,rgba(245,198,94,.25),transparent 55%),
      linear-gradient(145deg,#173e30,#061e18);
}
.flip-icon {font-size:65px;line-height:1.2;}
.flip-heading {
    color:#ffe39a;
    font-family:'Playfair Display',serif;
    font-size:27px;
}
.flip-caption {color:#e7e9df;font-size:13px;}
.flip-recipient {
    color:#ffe39a;
    font-family:'Playfair Display',serif;
    font-size:38px;
    font-weight:700;
    overflow-wrap:anywhere;
}
.reveal-progress {
    text-align:center;
    color:#f5c65e;
    font-size:12px;
    letter-spacing:2px;
    font-weight:700;
    margin:12px 0;
}
</style>
""", unsafe_allow_html=True)


# ---------- WIZARD UI ----------
st.session_state.setdefault("wizard_step", 0)
st.session_state.setdefault("reveal_index", 0)
st.session_state.setdefault("card_flipped", False)
st.session_state.setdefault("enable_pairing_rules", False)

st.session_state.setdefault("draft_participants", [])
st.session_state.setdefault("gift_challenge", "No challenge — surprise us!")
st.session_state.setdefault("group_name_input", "")
st.session_state.setdefault("budget_input", 1400)

st.markdown("""
<style>
.block-container {
    max-width: 1100px !important;
    padding-top: 2rem !important;
    padding-bottom: 2rem !important;
}
div[data-testid="stVerticalBlockBorderWrapper"] {
    background:linear-gradient(145deg,rgba(13,58,44,.94),rgba(4,35,27,.96));
    border:1px solid rgba(245,198,94,.45);
    border-radius:24px;
    box-shadow:0 18px 55px rgba(0,0,0,.24);
}
.wizard-brand {
    text-align:center;
    color:#f5c65e;
    font-family:'Playfair Display',serif;
    font-size:22px;
    letter-spacing:2px;
    margin:8px 0 22px;
}
.wizard-title {
    text-align:center;
    color:#ffe39a;
    font-family:'Playfair Display',serif;
    font-size:34px;
    margin:5px 0 8px;
}
.wizard-subtitle {
    text-align:center;
    color:#c6d2c8;
    font-size:14px;
    margin-bottom:22px;
}
.wizard-step {
    color:#f5c65e;
    font-size:11px;
    font-weight:700;
    letter-spacing:2px;
    text-align:center;
    margin-bottom:12px;
}
.wizard-art {
    font-size:76px;
    text-align:center;
    padding:15px;
    filter:drop-shadow(0 8px 15px rgba(245,198,94,.18));
    animation:giftFloat 3s ease-in-out infinite;
}
@keyframes giftFloat {
    0%,100% {transform:translateY(0);}
    50% {transform:translateY(-8px);}
}
@keyframes frameIn {
    from {opacity:0;transform:translateY(14px) scale(.99);}
    to {opacity:1;transform:translateY(0) scale(1);}
}
div[data-testid="stVerticalBlockBorderWrapper"] {
    animation:frameIn .35s ease both;
}
.participant-row {
    display:flex;
    align-items:center;
    gap:12px;
    padding:12px 14px;
    margin:7px 0;
    border:1px solid rgba(245,198,94,.28);
    border-radius:13px;
    background:rgba(255,255,255,.045);
    animation:frameIn .25s ease both;
}
.participant-number {color:#f5c65e;font-weight:700;font-size:12px;}
.participant-name {color:#fff4d7;font-weight:600;}
.participant-sparkle {color:#f5c65e;margin-left:auto;}
.wizard-footer {
    text-align:center;
    color:#9eb3a5;
    font-size:11px;
    margin-top:20px;
}
.stButton > button {
    transition:transform .18s ease,filter .18s ease;
}
.stButton > button:hover {
    transform:translateY(-2px);
    filter:brightness(1.08);
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="wizard-brand">✦ A LITTLE HOLIDAY MAGIC ✦</div>',
    unsafe_allow_html=True,
)

steps = ["Welcome", "Group", "Guests", "Gift rules", "Reveal"]
step = st.session_state.wizard_step

st.progress((step + 1) / len(steps))
st.markdown(
    f'<div class="wizard-step">STEP {step + 1} OF 5 · {steps[step].upper()}</div>',
    unsafe_allow_html=True,
)

# Keep the content inside a real Streamlit card.
outer_left, main_card, outer_right = st.columns([1, 2.2, 1])
with main_card:
    with st.container(border=True):

        # ---------- FRAME 1: WELCOME ----------
        if step == 0:
            st.markdown('<div class="wizard-title">Secret Santa, Sorted.</div>', unsafe_allow_html=True)
            st.markdown(
                '<div class="wizard-subtitle">A little surprise. A lot of joy. '
                'Bring your people together.</div>',
                unsafe_allow_html=True,
            )
            st.markdown('<div class="wizard-art">🦌 🎅🏻 🎁</div>', unsafe_allow_html=True)
            st.markdown(
                "<div class='wizard-subtitle'>"
                "Create your group, invite your favourite people, "
                "set the rules and let the holiday magic begin."
                "</div>",
                unsafe_allow_html=True,
            )
            st.write("")
            if st.button("Let's make some magic  →", use_container_width=True):
                st.session_state.wizard_step = 1
                st.rerun()

        # ---------- FRAME 2: GROUP DETAILS ----------
        elif step == 1:
            st.markdown('<div class="wizard-title">Name your exchange</div>', unsafe_allow_html=True)
            st.markdown(
                '<div class="wizard-subtitle">First, give this little tradition a name.</div>',
                unsafe_allow_html=True,
            )
            st.text_input(
                "Group name",
                placeholder="e.g. The December Gift Club",
                key="group_name_input",
            )
            st.number_input(
                "Gift budget (₹)",
                min_value=1,
                max_value=100000,
                step=100,
                key="budget_input",
            )
            st.write("")
            back, next_col = st.columns(2)
            with back:
                if st.button("← Back", use_container_width=True):
                    st.session_state.wizard_step = 0
                    st.rerun()
            with next_col:
                if st.button("Continue to guests →", use_container_width=True):
                    st.session_state.wizard_step = 2
                    st.rerun()

        # ---------- FRAME 3: PARTICIPANTS ----------
        elif step == 2:
            st.markdown("<div class='wizard-title'>Who's in? 🎄</div>", unsafe_allow_html=True)
            st.markdown(
                '<div class="wizard-subtitle">Add one person at a time. '
                'Everyone appears in the order they join.</div>',
                unsafe_allow_html=True,
            )

            with st.form("wizard_add_guest", clear_on_submit=True):
                new_name = st.text_input(
                    "Participant name",
                    placeholder="Enter a name",
                )
                add_clicked = st.form_submit_button(
                    "＋ Add participant",
                    use_container_width=True,
                )

            if add_clicked:
                name = new_name.strip()
                if not name:
                    st.warning("Enter a name first.")
                elif any(p.casefold() == name.casefold()
                         for p in st.session_state.draft_participants):
                    st.warning(f"{name} is already on the guest list.")
                else:
                    st.session_state.draft_participants.append(name)
                    st.rerun()

            people = st.session_state.draft_participants
            st.markdown(f"**GUEST LIST · {len(people)} PEOPLE**")

            if people:
                for index, person in enumerate(people):
                    name_col, remove_col = st.columns([5, 1])
                    with name_col:
                        st.markdown(
                            f'<div class="participant-row">'
                            f'<span class="participant-number">{index + 1:02}</span>'
                            f'<span class="participant-name">{html.escape(person)}</span>'
                            f'<span class="participant-sparkle">✦</span></div>',
                            unsafe_allow_html=True,
                        )
                    with remove_col:
                        if st.button("✕", key=f"wizard_remove_{index}"):
                            st.session_state.draft_participants.pop(index)
                            st.rerun()
            else:
                st.info("Your guest list is waiting for its first elf.")

            st.write("")
            back, next_col = st.columns(2)
            with back:
                if st.button("← Back", use_container_width=True):
                    st.session_state.wizard_step = 1
                    st.rerun()
            with next_col:
                if st.button(
                    "Continue to gift rules →",
                    use_container_width=True,
                    disabled=len(people) < 2,
                ):
                    st.session_state.wizard_step = 3
                    st.rerun()

        # ---------- FRAME 4: GIFT RULES ----------
        elif step == 3:
            st.markdown('<div class="wizard-title">Add a little twist ✨</div>', unsafe_allow_html=True)
            st.markdown(
                '<div class="wizard-subtitle">Choose a gift quest and set any '
                'pairings that should be avoided.</div>',
                unsafe_allow_html=True,
            )

            st.selectbox(
                "Gift quest",
                [
                    "No challenge — surprise us!",
                    "Something handmade or personalised",
                    "A gift that makes them laugh",
                    "Something cosy for winter",
                    "A tiny luxury under the budget",
                    "Something nostalgic",
                    "A gift in their favourite colour",
                    "Support a local maker",
                    "The most thoughtful ₹200 surprise",
                ],
                key="gift_challenge_input",
            )

            st.markdown("**🚫 Pairing rules**")
            use_rules = st.checkbox(
                "I want to add pairing restrictions",
                key="enable_pairing_rules",
            )

            if use_rules:
                st.caption("Add one rule per line. Names must match your guest list.")
                st.text_area(
                    "Pairing commands",
                    placeholder=(
                        "Priya: Sam, Maya\\n"
                        "!avoid Aarav <-> Maya\\n"
                        "!avoid Sam -> Priya"
                    ),
                    height=115,
                    key="pairing_commands",
                )
                st.caption(
                    "Person: Person, Person = one-way · "
                    "!avoid A -> B = one-way · !avoid A <-> B = mutual"
                )
            else:
                st.caption("No restrictions selected. Everyone is eligible for the draw.")

            back, create_col = st.columns(2)
            with back:
                if st.button("← Back", use_container_width=True):
                    st.session_state.wizard_step = 2
                    st.rerun()
            with create_col:
                create_clicked = st.button(
                    "Create my draw 🎁",
                    use_container_width=True,
                    type="primary",
                )

            if create_clicked:
                participants = list(st.session_state.draft_participants)
                exclusions = {}
                try:
                    for line in (st.session_state.get("pairing_commands", "") if st.session_state.enable_pairing_rules else "").splitlines():
                        line = line.strip()
                        if not line:
                            continue

                        if line.lower().startswith("!avoid"):
                            rule = line[6:].strip()
                            if "<->" in rule:
                                first, second = [x.strip() for x in rule.split("<->", 1)]
                                if not first or not second:
                                    raise ValueError(f"Invalid mutual rule: {line}")
                                exclusions.setdefault(first, []).append(second)
                                exclusions.setdefault(second, []).append(first)
                            elif "->" in rule:
                                giver, recipient = [x.strip() for x in rule.split("->", 1)]
                                if not giver or not recipient:
                                    raise ValueError(f"Invalid one-way rule: {line}")
                                exclusions.setdefault(giver, []).append(recipient)
                            else:
                                raise ValueError(f"Invalid command: {line}")
                        elif ":" in line:
                            giver, recipients = line.split(":", 1)
                            giver = giver.strip()
                            if not giver:
                                raise ValueError("An exclusion rule has an empty name.")
                            exclusions.setdefault(giver, []).extend(
                                x.strip() for x in recipients.split(",") if x.strip()
                            )
                        else:
                            raise ValueError(f"Invalid rule: {line}")

                    result = generate_assignments(participants, exclusions)

                    st.session_state.assignments = result
                    st.session_state.participants = participants
                    st.session_state.exclusions = exclusions
                    st.session_state.group_name = (
                        st.session_state.group_name_input.strip() or "Secret Santa"
                    )
                    st.session_state.budget = st.session_state.budget_input
                    st.session_state.gift_challenge = st.session_state.gift_challenge_input
                    st.session_state.revealed_person = None
                    st.session_state.last_dropout_summary = None
                    st.session_state.reveal_index = 0
                    st.session_state.card_flipped = False
                    st.session_state.wizard_step = 4
                    st.rerun()

                except ValueError as error:
                    st.error(str(error))


        # ---------- FRAME 5: REVEAL ----------
        elif step == 4:
            st.markdown('<div class="wizard-title">The secret draw 🎄</div>', unsafe_allow_html=True)
            st.markdown(
                f'<div class="wizard-subtitle">{html.escape(st.session_state.group_name)}'
                f' · ₹{st.session_state.budget:,} per gift</div>',
                unsafe_allow_html=True,
            )

            if st.session_state.assignments:
                people = st.session_state.participants
                index = st.session_state.reveal_index

                if index < len(people):
                    current_person = people[index]

                    st.markdown(
                        f'<div class="reveal-progress">PLAYER {index + 1} '
                        f'OF {len(people)} · PASS THE DEVICE</div>',
                        unsafe_allow_html=True,
                    )
                    st.markdown(
                        f'<div class="wizard-subtitle">'
                        f'Hand the device to <b>{html.escape(current_person)}</b>. '
                        f'Only they should flip this card.</div>',
                        unsafe_allow_html=True,
                    )

                    if st.session_state.card_flipped:
                        recipient = st.session_state.assignments[current_person]
                        st.markdown(
                            '<div class="flip-stage"><div class="flip-inner flipped">'
                            '<div class="flip-face flip-front">'
                            '<div class="flip-icon">🎁</div>'
                            '<div class="flip-heading">Your secret</div>'
                            '</div>'
                            '<div class="flip-face flip-back">'
                            '<div class="flip-caption">YOU ARE THE SECRET SANTA FOR</div>'
                            f'<div class="flip-recipient">{html.escape(recipient)}</div>'
                            '<div class="flip-caption">Make their holiday magical ✨</div>'
                            '</div></div></div>',
                            unsafe_allow_html=True,
                        )

                        if st.button("🔒 Hide card & pass to next player", use_container_width=True):
                            st.session_state.card_flipped = False
                            st.session_state.reveal_index += 1
                            st.rerun()
                    else:
                        st.markdown(
                            '<div class="flip-stage"><div class="flip-inner">'
                            '<div class="flip-face flip-front">'
                            '<div class="flip-icon">🎁</div>'
                            '<div class="flip-heading">A gift awaits...</div>'
                            '<div class="flip-caption">Your assignment is sealed inside.</div>'
                            '<div class="flip-caption">Keep your screen private.</div>'
                            '</div></div></div>',
                            unsafe_allow_html=True,
                        )

                        if st.button("✨ Flip my secret card", use_container_width=True):
                            st.session_state.card_flipped = True
                            st.rerun()

                else:
                    st.markdown('<div class="wizard-title">Everyone has their secret! 🎉</div>', unsafe_allow_html=True)
                    st.markdown(
                        '<div class="wizard-art">🎄 🎁 🎄</div>'
                        '<div class="wizard-subtitle">The cards are sealed. '
                        'Let the gift-giving begin!</div>',
                        unsafe_allow_html=True,
                    )

                st.caption(
                    "Shared-device demo: each person should reveal their card privately. "
                    "Assignments are not protected by individual accounts."
                )

                st.divider()
                with st.expander("Exchange management · organiser only"):
                    st.caption(
                        f"{len(st.session_state.participants)} participants · "
                        f"₹{st.session_state.budget:,} budget"
                    )
                    leaving = st.selectbox(
                        "Participant who dropped out",
                        st.session_state.participants,
                        key="wizard_dropout_" + str(len(st.session_state.participants)),
                    )

                    if st.button("Remove & regenerate draw", use_container_width=True):
                        remaining = [
                            p for p in st.session_state.participants if p != leaving
                        ]
                        if len(remaining) < 2:
                            st.error("At least two participants must remain.")
                        else:
                            remaining_keys = {p.casefold() for p in remaining}
                            active_exclusions = {
                                giver: [
                                    r for r in recipients
                                    if r.casefold() in remaining_keys
                                ]
                                for giver, recipients in st.session_state.exclusions.items()
                                if giver.casefold() in remaining_keys
                            }
                            try:
                                previous = st.session_state.assignments
                                updated = regenerate_after_dropout(
                                    previous, remaining, active_exclusions
                                )
                                preserved = sum(
                                    1 for giver, recipient in previous.items()
                                    if giver in updated and updated[giver] == recipient
                                )
                                st.session_state.assignments = updated
                                st.session_state.participants = remaining
                                st.session_state.exclusions = active_exclusions
                                st.session_state.revealed_person = None
                                st.session_state.reveal_index = 0
                                st.session_state.card_flipped = False
                                st.session_state.last_dropout_summary = (
                                    f"{leaving} removed · {preserved} existing matches preserved."
                                )
                                st.rerun()
                            except ValueError as error:
                                st.error(str(error))

                    if st.session_state.last_dropout_summary:
                        st.success(st.session_state.last_dropout_summary)

            back_col, new_col = st.columns(2)
            with back_col:
                if st.button("← Back to setup", use_container_width=True):
                    st.session_state.wizard_step = 3
                    st.rerun()
            with new_col:
                if st.button("Start a new exchange", use_container_width=True):
                    for key in defaults:
                        st.session_state[key] = defaults[key]
                    st.session_state.wizard_step = 0
                    st.session_state.draft_participants = []
                    st.session_state.group_name_input = ""
                    st.session_state.budget_input = 1400
                    st.session_state.pairing_commands = ""
                    st.session_state.enable_pairing_rules = False
                    st.session_state.gift_challenge_input = "No challenge — surprise us!"
                    st.session_state.reveal_index = 0
                    st.session_state.card_flipped = False
                    st.rerun()

st.markdown(
    '<div class="wizard-footer">Made with a little holiday magic · Secret Santa, Sorted 🎄</div>',
    unsafe_allow_html=True,
)
