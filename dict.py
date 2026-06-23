details={}
details={
    "name":"laxmi",
    "age": 19,
    "city":"hyd"
}
print(details)
details.pop("name")
print(details)


details["city"]="khm"
print(details)


print(details.get("age"))



student={"name":"prasanna","age":20,"course":"python"}


print(student.keys())
print(student.values())
print(student.items())

print(student.get("age"))



student.pop("course")
print(student)

student["name"]="chinnu"
print(student)








