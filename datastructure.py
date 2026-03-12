# list datastructure
# ordered
# indexed
#changeable/mutable

names=["Onyi","Kylie","Jenna","Sugma","Balls"]
names.append("Samuel")
names.insert(1,"Nisha")
print(names)
names[0]="Onyi"


print(f"My name is {names[0]}")

# tuples datastructure
# ordered
# indexed
# unchangeable/immutable

country=("Kenya","Latvia","Sweden","Japan","Singapore")
print(country)
print(f"I was born in {country[4]}")

# set datastructure
# unordered
# no index

cars={"Mazda","Subaru","BMW","Porsche","Nissan"}
print(cars)

# dictionary datastructure
# key value pair
# mutable

staff={"name":"Erick","Age":30,"Salary":"Ksh. 250,000/="}
print(f"Employee name is {staff['name']}")
print(f"Employee age is {staff['Age']}")

