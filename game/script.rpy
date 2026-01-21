# =========================
# Characters
# =========================
define t   = Character("Tala")
define n   = Character(None)        # Narrator
define m   = Character("???")       # Unknown voice (mirror, early)
define mir = Character("Mir")       # Mirror (after reveal)
define j   = Character("Janitor")
define mm  = Character("Mouse Mask")
define hm  = Character("Headmaster")
define s   = Character("???")       # Student voice

# Optional: simple variables to remember choices
default tala_intro_tone = "neutral"
default mir_question = "none"
default headmaster_tone = "neutral"

# =========================
# Start
# =========================
label start:

    # --- Background placeholder ---
    # Replace with your actual background image later, e.g.:
    # image bg storage_room = "bg/storage_room.png"
    scene bg storage_room
    with fade

    # --- Narration: Prologue ---
    n "Once upon a time, in a land far… far… away.."
    n "There lived a princess locked within an ornate castle of glass."
    n "As lonely as this princess was, she found solace in the many fairytales in her library."
    n "Stories of knights in shining armor, terrifying beasts and last but not least… a true love’s kiss."
    n "The princess wondered why it was only she who had not yet been freed from her diamond cage."
    n "She wondered what sin she had committed to deserve such solitude."
    n "And with that sorrow in her heart, she wrote stories of all she longed for."
    n "From dawn to dusk, her fingers blackened with ink,"
    n "And the castle, so ornate and cold,"
    n "Became the heart of the princess who longed for a different destiny."

    # --- Tala wakes ---
    t "…huh?"
    t "Where am I?"

    n "When I opened my eyes, I was greeted by an unfamiliar room."
    n "Loose papers carpeted the floor, scrawled with half-finished stories and frantic notes."
    n "Books were stacked to the ceiling, some bound in leather, others barely holding together."
    n "Crates and boxes crowded the corners like they’d been abandoned mid-thought."
    n "The windows were tall and caked with dust, glass fractured into ornate patterns."
    n "Light filtered through weakly, catching in the air."
    n "Every movement stirred thick clouds of dust,"
    n "like the room hadn’t been breathed in for years."
    n "My head felt fuzzy."
    n "Heavy."
    n "Like I’d been dragged out of a dream without my consent."

    # --- Unknown voice ---
    m "Excuse me, miss, would you kindly get off of me?"

    n "I jolted upright."
    n "Beneath where I had been lying sat a small, handheld mirror."
    n "My eyes darted around the room."
    n "No one else was there."

    t "…?"

    m "Unfortunately, I am not out there. I am in here."

    t "The mirror…?"

    m "Yes. The mirror. Now, who are you and what exactly are you doing here?"

    # =========================
    # Menu 1: Tala's response tone
    # =========================
    menu:
        "How do you respond?"

        "Ah… my name is Tala. First of all, I don’t know where I am, so how could I possibly know what I’m doing here?":
            $ tala_intro_tone = "defensive"
            t "Ah… my name is Tala. First of all, I don’t know where I am, so how could I possibly know what I’m doing here?"
        "I think I should be asking you that. Who are you? Where am I?":
            $ tala_intro_tone = "direct"
            t "I think I should be asking you that. Who are you? Where am I?"
        "You’re a talking mirror and you’re asking me questions?!":
            $ tala_intro_tone = "shocked"
            t "You’re a talking mirror and you’re asking me questions?!"

    m "Let us simplify things, where are you from?"

    t "Toronto. Toronto, Canada."

    m "I have never heard of such a place."
    m "You are not lying to avoid explanation, are you?"

    n "Her striking blue eyes made her gaze all the more frigid."
    n "It sent chills down my spine, though I wondered truly what a talking mirror could do to me."

    t "I am not lying, I am from Canada."
    t "You have to have heard about Canada before, we’re right above the USA, you know?"
    t "The cold, maple syrup, polite place?"

    m "I see… then you truly are not from this world."
    m "I should have suspected as such from your… alternative fashion style."

    t "Okay, so where exactly am I then?"
    t "We have narrowed down that I am not on Earth, even though that should be IMPOSSIBLE."

    m "For a lady, you are remarkably loud."
    m "Still, I suppose panic excuses discourtesy."

    m "Allow me to clarify."
    m "You seemed to have found yourself in the Convallaria Empire."
    m "To be more specific, this room that you are standing in is within the {i}Glass Castle{/i} known formally as the {i}Royal Academy{/i}."

    t "I don- What does that even mean? Okay let me think for a second."

    n "I turned away from the mirror, taking a second to truly take in my surroundings."
    n "If I were to believe the talking mirror, this is not a dream and from her voice, I am in trouble."
    n "Luckily, I could understand the language, from the frantic scribbling that littered the paper scattered across the floor to the words of the mirror."
    n "Turning back, I faced my only option at the moment."
    n "The beautiful lady in the mirror whose face seemed to be frozen in a sullen expression."

    t "Okay, I am all ears. Explain, please."

    m "I see, as I mentioned before, you find yourself in the prestigious Royal Academy."
    m "This is a type of college that gathers figures of legend and folklore to prepare them for the roles Fate has assigned."

    t "So this place is extremely prestigious… why is this room such a mess?"
    t "This can’t be a classroom nor can it be a dorm."
    t "Is this a storage room?"

    m "Well, it was a dormitory, though it has been sealed for quite some time."
    m "I believe that should explain its disrepair."

    t "But the papers, the books, what-"

    m "This is the result of decades of neglect."
    m "That is the answer."
    m "Now you are probably wondering who I am, you may call me Mir."

    t "Is that a nickname or…?"

    m "A convenience."

    # Switch speaker tag from ??? to Mir after reveal
    # (We keep "m" earlier, now we use "mir".)

    # =========================
    # Menu 2: Ask Mir
    # =========================
    menu:
        "What do you ask Mir?"
        "So you're trapped inside the mirror? Or are you able to leave at any time?":
            $ mir_question = "trapped"
            mir "I will not speak of my story as we have yet to discover yours."
            mir "For now, my being is that of the mirror."
            mir "Let us leave it at that."
            mir "I suggest you trust me despite my mystery because I will be the only one on your side here."
            t "That doesn't give me much confidence..."

        "Why does this room feel... different?":
            $ mir_question = "room"
            mir "Because it remembers someone who no longer belongs here."
            n "For a second it felt like Mir's mask formed a small crack, whether good or bad is yet to be understood."
            t "Why would that even matter though... a room is a room..."

        "Is there anything I should be worried about? Specifically anything that could threaten my life?":
            $ mir_question = "danger"
            mir "As an anomaly, the world will be harsh towards you."
            mir "It always is."
            mir "Think of no one as your friend, not even me."
            t "You told me to trust you but-"

    # --- Janitor interruption ---
    j "Hello…?"
    j "Is someone there?"

    n "Footsteps approach the door."
    n "The handle rattled."

    mir "Be silent. And if the door opens, do as I say."

    n "Her urgent voice struck me with fear."
    n "The door creaked open."

    # --- Hallway ---
    scene bg hallway
    with fade

    j "AH!! Oh my! Oh dear!"

    n "Two floating gloves dropped to the floor with a heavy thud,"
    n "drawing the attention of the passing students who gathered in the hallway, murmuring."

    mir "Quickly, put me in your pocket!"

    n "Her voice was hushed but just as urgent."
    n "My body moved before my mind caught up."
    n "I knelt beside the fallen gloves, feeling every stare burn into me."

    t "Are- are you ok-"

    n "Then I saw it— the ornate halls, the stained glass, the students dressed like they had stepped out of history."
    n "I officially believed Mir."

    mm "What is all this commotion-"

    n "A man stepped forward, face hidden behind a carnival mouse mask."
    n "From the way the students parted, I could understand his importance."

    mm "Follow me."

    n "His voice was cold."
    n "His glass heels clicked sharply against marble as he led me through halls of stained glass"
    n "and towering murals of kings, saints and beasts."
    n "Every step felt wrong."

    # --- Headmaster office ---
    scene bg headmasters_office
    with fade

    hm "Welcome, Miss…?"

    t "Tala."

    hm "I see."
    hm "Allow me to introduce myself, I am the Headmaster of Royal Academy."
    hm "It is most unusual to receive a student after the semester has begun,"
    hm "especially one found inside a sealed chamber, one unassigned to any student."
    hm "Explain yourself."

    # =========================
    # Menu 3: Headmaster response tone
    # =========================
    menu:
        "How do you respond?"
        "Argumentative":
            $ headmaster_tone = "argumentative"
            t "First and foremost, I would like to say that I am ALREADY a student at the University of Toronto!"
            t "I am not from Convallaria so if you would please show me how to get home, that would be much appreciated."
            hm "I can understand your distress and I empathize with you but we are simply trying to get to the bottom of this."
            hm "Please refrain from lashing out as it seems, Royal Academy is your only option at the moment."
            hm "Alas, I have never heard of Toronto before, I take it that you aren't joking."
        "Nervous":
            $ headmaster_tone = "nervous"
            t "Pardon me, I'm sorry, I don't understand anything, I don't know what is going on, are those gloves okay?"
            t "I just want to go back home."
            t "All I did was take a nap."
            t "This isn't real, right?"
            hm "I can understand your distress and I empathize with you but we are simply trying to get to the bottom of this."
            hm "Please refrain from lashing out as it seems, Royal Academy is your only option at the moment."
            hm "I must assure you, this is very real."
        "Polite":
            $ headmaster_tone = "polite"
            t "As I said, my name is Tala."
            t "I am not from Convallaria, in fact, it seems I am not from this world."
            t "Is there any way to return me home? I believe there must have been a mistake…"
            hm "I can understand your distress and I empathize with you but saying you are from another world seems… unrealistic."

    mm "Headmaster, we should contact the Empire. They will know what to do with her."

    s "I agree with Goldie, isn’t taking on a stray just asking for trouble?"
    s "She is also a woman, such a presence invites the temptation to lead the men away from their fated paths."

    hm "Enough."
    hm "Royal Academy does not invite students,"
    hm "It recognizes them."
    hm "Each scroll binds Fate to this castle, each dormitory reflects the soul it houses."
    hm "While you arrived without a scroll, you still appeared within a dorm."
    hm "An anomaly but one selected by Fate."

    mm "Sir-"

    hm "To expel her would be to deny Fate’s jurisdiction."
    hm "Miss Tala, you will remain here, not as a student but as an observed variable."
    hm "Of course, under three conditions."
    hm "First: You will work as a Janitor. Until your role is clarified, you will be given this role."
    hm "Second: You will obey Academy law. This is expected of staff and students alike."
    hm "Third: You will be accompanied by a member of the Student Council at all times."
    hm "They exist to preserve narrative order, as an irregularity, I cannot trust you to walk entirely freely."

    mir "This is the closest thing to mercy you will receive."

    hm "Refuse, and the Empire will decide your fate."
    hm "Now tell me, Miss Tala,"
    hm "Will you remain within the Glass Castle?"

    # =========================
    # Menu 4: Stay or die
    # =========================
    menu:
        "Your choice"
        "Yes":
            t "I agree to your terms. Thank you for your mercy."
            return
        "NO YOU DIE YOU DIE YOU DIE":
            n "You get handed over to the Empire."
            n "They decide you have no use."
            n "You die."
            return
