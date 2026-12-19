class Book:
    def __init__(self, title, author, price):
        self.title= title
        self.author= author
        self.price= price

    def describe(self):
        return f"{self.title} by {self.author} - Rs. {self.price}"

book1 = Book("Python", "Abc", 500)
book2 = Book("java", "xyz", 700)

print(book1.describe())
print(book2.describe())
    