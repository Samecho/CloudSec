import json

def add_user():
    new_user = {
        "user_id": 5,
        "first_name": "Yutong",
        "last_name": "Zha",
        "email": "zhayutong@gmail.com",
        "role": "Intern",
        "is_active": True,
        "last_login": "2025-12-01T10:59:20Z"
    }

    with open('userData.json', 'r') as f:
        data = json.load(f)

    data['users'].append(new_user)

    with open('userData.json', 'w') as f:
        json.dump(data, f, indent=4)
    
    print("User Yutong Zha added.")

def find_last_login():
    with open('userData.json', 'r') as f:
        data = json.load(f)
    
    users = data['users']
    last_person = users[0]

    for user in users:
        if user['last_login'] > last_person['last_login']:
            last_person = user
    
    print(f"Last login: {last_person['first_name']} {last_person['last_name']}")

def handle_missing_fields():
    with open('userData.json', 'r') as f:
        data = json.load(f)
    
    print("Checking fields safely:")
    for user in data['users']:
        phone = user.get("phone", "N/A")
        print(f"{user['first_name']}: {phone}")

add_user()
find_last_login()
handle_missing_fields()