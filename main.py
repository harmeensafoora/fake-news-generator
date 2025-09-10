import streamlit as st
import random

subjects = [
    "scientists",
    "politicians",
    "celebrities",
    "robots",
    "aliens",
    "school students",
    "college professors",
    "dogs",
    "cats",
    "penguins",
    "astronauts",
    "gamers",
    "tiktok influencers",
    "grandparents",
    "ghosts",
    "time travelers",
    "billionaires",
    "wizards",
    "programmers",
    "food delivery guys"
]

actions = [
    "discover",
    "ban",
    "invent",
    "accidentally create",
    "secretly launch",
    "sue",
    "replace",
    "fall in love with",
    "declare war on",
    "mistake for",
    "start a protest against",
    "turn into",
    "eat too much of",
    "break world record for",
    "announce marriage with",
    "transform into",
    "get addicted to",
    "forget how to",
    "build world’s first"
]

places_or_things = [
    "mars",
    "the moon",
    "underwater cities",
    "local tea shop",
    "metro stations",
    "hogwarts",
    "antarctica",
    "outer space",
    "college canteen",
    "virtual reality",
    "a whatsapp group",
    "instagram",
    "parliament",
    "mcdonald’s",
    "youtube",
    "inside a video game",
    "airport",
    "jungle",
    "the sahara desert",
    "secret government lab"
]

st.title("Fake News Generator")
st.write("100% Unreliable, 200% Entertaining")

if st.button("Generate Headline"):
    st.success(f"BREAKING NEWS: {random.choice(subjects)} {random.choice(actions)} {random.choice(places_or_things)}")
