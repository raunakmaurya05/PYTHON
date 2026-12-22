info ={
    "Name":"Raunak",
    "Age": 21,
    "Branch":"CSE(AIML)"
}
print(info.items())
print(info.keys())
print(info.values())
info.update({"Age":21,"City":"Kolkata"})
print(info)
print(info.get("Name"))   # it wil  give none for undefine name or things  
print(info["Name"])  # it will  show erreo for undefine name or things
info.setdefault("city","Delhi")
print(info)