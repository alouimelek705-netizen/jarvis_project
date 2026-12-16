import datetime
from app import open_app
from files import open_file, find_file
import subprocess

def youtube_search(query):
    url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}"
    subprocess.Popen([
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            "--processStart",url
        ])
    return "Opened YouTube search"

def google_search(query):
    url =f"https://www.google.com/search?q={query.replace(' ', '+')}"
    subprocess.Popen([
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            "--processStart",url
        ])
    return "Opened google search"


def get_time(_=None):
    return datetime.datetime.now().strftime("%H:%M:%S")

def calculator(expression):
    try:
        return eval(expression)
    except:
        return "error"
    

# ===== save ==== 
def save(text):
    f=open("notes.txt","a")
    f.write(text +"\n")
    return "saved"


def read(_=None):
    f=open("notes.txt","r")
    return f.read()


tools = {
    "time": get_time,
    "calc": calculator,
    "save": save,
    "read": read,
    "youtube": youtube_search,
    "google": google_search,
    "open": open_app,
    "file": open_file,
    "find": find_file

}
