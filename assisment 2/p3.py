# Easy (8 Marks)
# 1. Create a Book class with a constructor to initialize Book ID, Title and Author. (4)
# 2. Create two Book objects and display their details using a method. (4)
# Moderate (20 Marks)
# 3. Implement getter and setter methods for Book Price using encapsulation. (4)
# 4. Create a method to calculate late return fines. Fine = ₹5 per day after the due date. (4)
# 5. Create a Library container class to store multiple Book objects and display all books. (4)
# 6. Handle exceptions when the user enters a negative book price or invalid book ID. (4)
# 7. Use the datetime module to store the book issue date and calculate the return date. (4)
# Difficult (12 Marks)
# 8. Create a fine.py module containing a function to calculate library fines and import it into the main program. (4)
# 9. Create a DigitalBook class that inherits from Book and override the display method. (4)
#  10. Create a thread to generate a library report using threading, sleep() and join(). (4)



class Book:
    def __init__(self,id,title,author):
        self.id = id
        self.title = title
        self.author = author
        self.__price = 0

    def details(self):
        print ("ID :",self.id)
        print ("TITLE: ",self.title)
        print ("AUTHOR: ",self.author)

    def set_price(self,price):
        if price >= 0 and price <= 999:
            self.__price = price
        else:
            print("amount under 999 please")

    def get_price(self):
        return self.__price


B1 = Book(101,"abc","abc")
B1.set_price(998)

B2 = Book(102,"xyz","xyz")
B2.set_price(1000)
B1.details()
print(B1.get_price())
B2.details()
print(B2.get_price())
