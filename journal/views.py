from django.shortcuts import redirect, render
from . import storage
import markdown2
import random
from django.http import HttpResponse


# Create your views here.
def index (request):
   return render(request,"journal/index.html",{
      "entries": storage.list_entries()
   })

def entry(request,title):
   text=storage.get_entry(title)
   if text is None:
      return render(request,"journal/error.html",{
         "title":title
      },status=404)
   html=markdown2.markdown(text ,safe_mode="escape",extras=["fenced-code-blocks"])
   return render(request,"journal/entry.html",{
      "title": title ,
      "content": html,
      "similar":storage.find_similar(title)
   })

def search(request):
    query = request.GET.get("q", "").strip()

    for title in storage.list_entries():
        if title.lower() == query.lower():
            return redirect("journal:entry", title=title)

    results = []
    for title in storage.list_entries():
        if query.lower() in title.lower():
            results.append(title)

    return render(request, "journal/search.html", {
        "query": query,
        "results": results
    })

def new_entry(request):
      if request.method == "POST":
         content = request.POST.get("content","").replace("\r\n","\n")
         title = request.POST.get("title","").strip()

         if not title or not content.strip():
            return render(request, "journal/new.html",{
               "error":"Please fill in both fields.",
               "title": title, "content": content
            })
         if not storage.is_Valid_title(title):
             return render(request,"journal/new.html",{
                 "error": "Title can only contain letters, numbers, spaces, - and _ (max 60).",
                 "title": title, "content": content
             })

         if not storage.save_entry(title,content):
            return render(request, "journal/new.html",{
               "error": f'"{title}" already exists',
                "title": title, "content": content
            })
         return redirect("journal:entry",title = title )
      return render(request,"journal/new.html")

def edit_entry(request, title):
    text = storage.get_entry(title)
    if text is None:
        return render(request, "journal/error.html", {"title": title}, status=404)

    if request.method == "POST":
        content = request.POST.get("content", "").replace("\r\n", "\n")
        if not content.strip():
            return render(request, "journal/edit.html", {
                "title": title, "content": content,
                "error": "Content cannot be empty."
            })
        storage.update_entry(title, content)
        return redirect("journal:entry", title= title)

    return render(request, "journal/edit.html", {
        "title": title, "content":text
    })

def random_entry(request):
    entries = storage.list_entries()
    if not entries:
        return redirect("journal:index")
    return redirect("journal:entry", title=random.choice(entries))
