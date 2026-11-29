# Tool 2 : User's profile output 

def user_profile(name, city, skills):
    users_profile_dictionary = {}
    
    username = name.strip().title()
    usercity = city.strip().title()
    userskills = len(skills.split(","))
    usersrole = users_profile_dictionary.get("role", "intern")

    users_profile_dictionary["name"] = username
    users_profile_dictionary["city"] = usercity
    users_profile_dictionary["skills"] = userskills
    users_profile_dictionary["role"] = usersrole

    return users_profile_dictionary

user_name = input("What's your name sir ? ")
user_city = input("What's your cities name sir ? ")
user_skills = input("What are your skills sir ? ")

print(user_profile(user_name, user_city, user_skills))