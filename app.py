from fastapi import FastAPI
from pydantic import BaseModel
from transformers import pipeline
import sqlite3

app = FastAPI()
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

# Setup SQLite
conn = sqlite3.connect("automation.db", check_same_thread=False)
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS emails (id INTEGER PRIMARY KEY, text TEXT, summary TEXT)")
cursor.execute("CREATE TABLE IF NOT EXISTS events (id INTEGER PRIMARY KEY, title TEXT, date TEXT)")
cursor.execute("CREATE TABLE IF NOT EXISTS notifications (id INTEGER PRIMARY KEY, message TEXT)")

# 📧 Email Input Schema
class EmailInput(BaseModel):
    email_text: str

@app.post("/summarize/")
def summarize_email(input_data: EmailInput):
    summary = summarizer(input_data.email_text, max_length=50, min_length=15, do_sample=False)[0]['summary_text']
    cursor.execute("INSERT INTO emails (text, summary) VALUES (?, ?)", (input_data.email_text, summary))
    conn.commit()
    return {"summary": summary}

# 📅 Event Input Schema
class EventInput(BaseModel):
    title: str
    date: str

@app.post("/event/")
def create_event(input_data: EventInput):
    cursor.execute("INSERT INTO events (title, date) VALUES (?, ?)", (input_data.title, input_data.date))
    conn.commit()
    return {"message": f"Event '{input_data.title}' created for {input_data.date}"}

# 🔔 Notification Input Schema
class NotificationInput(BaseModel):
    message: str

@app.post("/notify/")
def send_notification(input_data: NotificationInput):
    cursor.execute("INSERT INTO notifications (message) VALUES (?)", (input_data.message,))
    conn.commit()
    return {"message": "Notification saved!"}
