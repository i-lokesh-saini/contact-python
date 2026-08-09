contacts = [
    {
        "name": "lokesh",
        "phone": "7404631987"
    },
    {
        "name": "sunny",
        "phone": "9874563210",
    },
    {
        "name": "lakshay",
        "phone": "7410258963",
    }
]


def add_contact(name, phone):
    if len(phone) == 10 and len(name) > 0:
        contacts.append({"name": name, "phone": phone})
        print(f"Added {name}")
    else:
        print("Invalid phone number or name")

def list_contacts():
    if not contacts:
        print("No contacts yet")
        return
    for i, c in enumerate(contacts):
        print(f"{i + 1}. {c['name']} - {c['phone']}")

def search_contact(name,phone):
    if name:
        results = [c for c in contacts if name.lower() in c['name'].lower()]
    else:
        results = [c for c in contacts if c['phone'] == phone]
    if not results:
        print("Not found")
    for c in results:
        print(f"{c['name']} - {c['phone']}")


    

while True:
    response = input("what you want to do? (add/search/all/quit)")
    if response == "add":
        name = input("Enter your name: ")
        phone = input("Enter your phone: ")
        add_contact(name, phone)
    elif response == "search":
        searchask = input("search by name or phone : ")
        if searchask == "name":
            name = input("Enter your name: ")
            search_contact(name,None)
        elif searchask == "phone":
            phone = input("Enter your phone: ")
            search_contact(None,phone)
        else:
            print("Invalid response")
    
    elif response == "all":
        print("contacts:")
        for i, c in enumerate(contacts):
            print(f"{i+1}. name: {c['name']}")
            print(f"   phone: {c['phone']}")
    elif response == "quit":
        break
    else:
        print("Invalid response")
