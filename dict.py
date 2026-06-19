# Create empty dictionary
user_profile = {}

# Add data
user_profile[101] = "Naidu"
user_profile[102] = "Swami"
print("Initial Profiles:", user_profile)

#Update user name

user_profile[102]="Swami Reddy"
# Remove user profile 
n = 101

if n in user_profile:
    user_profile.pop(n)
    print("remove user id", n)
else:
    print("n not found")

print("Profiles after removal:", user_profile)
                                   