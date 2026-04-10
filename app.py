import matplotlib.pyplot as plt
import json
global contact_book
contact_book=[]
class Contact:
  def __init__(self,name,ph_no,category):
    self.name=name
    self.pho_no=ph_no
    self.category=category
    contact_book.append({'Name':(self.name),'Phone number':(self.pho_no),'Category':(self.category)})
  def search(self,name):
    if contact_book==[]:
      print("Contact book is empty")
      return
    else:
      c=0
      for i in contact_book:
        if (i['Name'].upper()==name.upper()):
          print(f"Name : {i['Name']}, Phone number : {i['Phone number']}, Category : {i['Category']}")
          break
        else:
          c+=1
      if c==len(contact_book):
        print("Contact not found")
  def find(self,name):
    c=0
    if contact_book==[]:
      return False
    else:
      for i in contact_book:
        if (i['Name']==name):
          return True
        else:
          c+=1
    if c==len(contact_book):
      return False
  def dispaly(self):
    for i in sorted(contact_book,key=lambda x:x['Name']):
      print(f"Name : {i['Name']}, Phone number : {i['Phone number']}, Category : {i['Category']}")
  def remove(self,name):
    for i in contact_book:
      if i['Name']==name:
        contact_book.remove(i)
        break
  def count(self):
    category_count = {}
    for i in contact_book:
      category = i['Category']
      if category in category_count:
        category_count[category] += 1
      else:
        category_count[category] = 1
    return category_count

  def graph(self,category_counts):
    category = list(category_counts.keys())
    counts = list(category_counts.values())
    plt.bar(category, counts)
    plt.xlabel('Category')
    plt.ylabel('Number of Contacts')
    plt.title('Number of Contacts by Category')
    plt.show()
print("\nWelcome to Contact Book")
obj=Contact('Rakesh','8331856658','Family')
try:
  with open('contact_book.json','r') as file:
    contact_book=json.load(file)
except:
  print("File not found. Starting with an empty file.")
while 1:
  print("\n-----Contact Menu-----")
  print("\n1.Adding a contact.","\n2.Removing a contact.","\n3.Display total contacts.",
        "\n4.Visualization of contacts.","\n5.Search a contact","\n6.Save and Exit")
  try:
      n=int(input("\nEnter your choice = "))
      if n==1:
          a=input("Enter contact name = ")
          for i in contact_book:
            if i['Name']==a:
              print("\nContact already exists")
              s=input("Do you want to updated y/n = ")
              if s=='y':
                obj.remove(a)
                try:
                  b=int(input("Enter phone number = "))
                except ValueError:
                  print("\nEnter a valid number")
                c=input("Enter category = ")
                obj=Contact(a,b,c)
                print("\nContact updated successfully")
                break
              elif s=='n':
                break
              else:
                print("Invalid choice")
          else:
            try:
              b=int(input("Enter phone number = "))
            except ValueError:
              print("Enter a valid number")
            c=input("Enter category = ")
            obj=Contact(a,b,c)
            print("\nContact added successfully")
          with open('contact_book.json','w') as file:
            json.dump(contact_book,file)
      elif n==2:
        a1=input("Enter contact name = ")
        if obj.find(a1):
          obj.remove(a1)
          print("\nContact removed successfully")
        else:
          print("\nContact not found")
        with open('contact_book.json','w') as file:
          json.dump(contact_book,file)
      elif n==3:
        obj.dispaly()
      elif n==4:
        cat=obj.count()
        obj.graph(cat)
      elif n==5:
        a2=input("Enter contact name to be searched = ")
        obj.search(a2)
      elif n==6:
        with open('contact_book.json','w') as file:
          json.dump(contact_book,file)
        print("Thank you! Bye!")
        break
      else:
        print("Invalid choice")
  except ValueError:
      print("Enter a valid digit.")