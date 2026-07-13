#To Do List
def add_to_list(tasks):
    while True:
          add = input("Add to list(or type exit):").lower()
          
          if add.lower() == "exit":
             return "== Exited add menu ==" 
             
             
          tasks.append(add)
          print(f"'{add}' added!")
    
            
def remove_from_list(tasks):
    while True:
          remove = input("Remove from list(or type exit):").lower()
          
          if tasks == []:
             return "List is empty!"
             
          if remove.lower() == "exit":
             return "== Exited remove menu =="
                
          if remove not in tasks:
             print ("Task is not available in list!")
             continue
             
          tasks.remove(remove)
          print(f"'{remove}' removed!")
    

def view_list(tasks):
    if tasks == []:
       return "No tasks!"
       
    print("=== Your Tasks ===")
    return tasks
   
def clear_list(tasks):
    tasks.clear()
    return "List cleared!"

def exit_list():
    return "== Exited List =="

print("=== To Do List ===")
print("1) Add to List")
print("2) Remove from List")
print("3) View List")
print("4) Clear List")
print("5) Exit")

tasks = []

while True:
     choice = input("Choose 1,2,3,4,5:")
     
     if choice not in ["1","2","3","4","5"]:  
           print("Invalid choice! Input again!")
           continue
     
     if choice == '1':
        print(add_to_list(tasks))
     if choice == '2':
         print(remove_from_list(tasks))    
     if choice == '3':
         print(view_list(tasks))
     if choice == '4':
         print(clear_list(tasks)) 
     if choice == '5':
         print(exit_list()) 
         break
    
                    