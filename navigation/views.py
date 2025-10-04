from django.shortcuts import render
import datetime
from . forms import Contact_form, PasswordValidationProject


# Create your views here.

def about(request, id):
    data = [
        {
            "userId": 1,
            "id": 1,
            "title": "sunt aut facere repellat provident occaecati excepturi optio reprehenderit",
            "body": "quia et suscipit suscipit recusandae consequuntur expedita et cum reprehenderit molestiae ut ut quas totam nostrum rerum est autem sunt rem eveniet architecto"
        },
        {
            "userId": 1,
            "id": 2,
            "title": "qui est esse",
            "body": "est rerum tempore vitae sequi sint nihil reprehenderit dolor beatae ea dolores neque fugiat blanditiis voluptate porro vel nihil molestiae ut reiciendis qui aperiam non debitis possimus qui neque nisi nulla"
        },
        {
            "userId": 1,
            "id": 3,
            "title": "ea molestias quasi exercitationem repellat qui ipsa sit aut",
            "body": "et iusto sed quo iure voluptatem occaecati omnis eligendi aut ad voluptatem doloribus vel accusantium quis pariatur molestiae porro eius odio et labore et velit aut"
        },
        {
            "userId": 1,
            "id": 4,
            "title": "eum et est occaecati",
            "body": "ullam et saepe reiciendis voluptatem adipisci sit amet autem assumenda provident rerum culpa quis hic commodi nesciunt rem tenetur doloremque ipsam iure quis sunt voluptatem rerum illo velit"
        },
        {
            "userId": 1,
            "id": 5,
            "title": "nesciunt quas odio",
            "body": "repudiandae veniam quaerat sunt sed alias aut fugiat sit autem sed est voluptatem omnis possimus esse voluptatibus quis est aut tenetur dolor neque"
        }                          
    ]
    
    return render(request, 'navigation/about.html', {"data": data ,"id": id})


def contact(request):
    context = {
        "name": "Nisan Hossain",
        "age": 24,
        "city": "Dhaka",
        "list": [1, 2, 3, 4, 5],
        "courses": [
            {"course_name": "Python", "duration": "3 months"},
            {"course_name": "Django", "duration": "4 months"},
            {"course_name": "JavaScript", "duration": "2 months"}
        ],
        "time": datetime.datetime.now(),
        "lorem": "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.",
        
    }
    return render(request, "./navigation/contact.html", context)


def submit_form(req):
    if req.method == "POST":
        name = req.POST.get("name")
        text = req.POST.get("text")
        select = req.POST.get("select")
        return render(req, "./navigation/form.html", {"name": name, "text": text, "select": select})
    else:
        return render(req, "./navigation/form.html")
    
    
def django_form(req):
    # form = Contact_form(req.POST)
    # if form.is_valid():
    #     print(form.cleaned_data)
    
    # return render(req, "navigation/django_form.html", {"form": form})
    
    if req.method == "POST":
        form = Contact_form(req.POST, req.FILES)
        if form.is_valid():
            file = form.cleaned_data['file']
            with open('./navigation/upload/' + file.name, "wb+") as destination:
                for chunck in file.chunks():
                    destination.write(chunck)
            print(file)
            print(form.cleaned_data)
            return render(req, "./navigation/django_form.html", {"form": form})
    else:
        form = Contact_form()
        
    return render(req, "./navigation/django_form.html", {"form": form})


