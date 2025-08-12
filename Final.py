#creating an empty list
my_list=[]
#using the append method to add items to my_list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
#replacing the value in the second position with 15
my_list[1]=15
#listing the new values 
new_values=[50,60,70]
#extending my_list
my_list.extend(new_values)
#removing the last item from my_list
my_list.pop()
#sorting my_list in ascending order
my_list.sort()
#printing the index of the value 30 in my list
print(my_list[2])