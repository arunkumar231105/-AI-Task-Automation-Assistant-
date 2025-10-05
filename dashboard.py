import streamlit as st
import sqlite3

st.title("🤖 AI Task Automation Assistant")

# Connect DB
conn = sqlite3.connect("automation.db")
cursor = conn.cursor()

# Show email summaries
st.header("📧 Email Summaries")
emails = cursor.execute("SELECT id, text, summary FROM emails").fetchall()
for e in emails:
    st.subheader(f"Email {e[0]}")
    st.write("Original:", e[1])
    st.success("Summary: " + e[2])

# Show events
st.header("📅 Calendar Events")
events = cursor.execute("SELECT title, date FROM events").fetchall()
for ev in events:
    st.write(f"📌 {ev[0]} — {ev[1]}")

# Show notifications
st.header("🔔 Notifications")
notifications = cursor.execute("SELECT message FROM notifications").fetchall()
for n in notifications:
    st.info(n[0])
