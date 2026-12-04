from django.conf import settings
import re

ENTRIES_DIR = settings.BASE_DIR / 'entries'
def list_entries():
    names=[]
    for file in ENTRIES_DIR.glob("*.md"):
        names.append(file.stem)
    return sorted(names)    

def get_entry(title):
    file = ENTRIES_DIR/f"{title}.md"
    if file.exists():
        return file.read_text(encoding="utf-8")
    return None

def save_entry(title,content):
    file = ENTRIES_DIR/f"{title}.md"
    if file.exists():
        return False
    file.write_text(content,encoding="utf-8")
    return True

def update_entry(title, content):
    file= ENTRIES_DIR/f"{title}.md"
    file.write_text(content, encoding="utf-8")

def is_Valid_title(title):
    return bool(re.fullmatch(r"[\w \-]{1,60}",title))

STOP_WORDS={"this","that","with","from","have","were","reason",
            "solution","problem","cause","fixed","typed",
            "error","page","instead"}    

def words_of(text):
    return {w.lower() for w in re.findall(r"\w{4,}",text)}-STOP_WORDS

def find_similar(title,limit=3):
    text=get_entry(title)
    if text is None:
        return[]
    mine=words_of(text)
    scored=[]
    for other in list_entries():
        if other == title:
            continue
        shared=mine & words_of(get_entry(other))
        if len(shared)>=2:
            scored.append((len(shared),other))
    scored.sort(reverse=True)
    return [name for score, name in scored[:limit]]        
