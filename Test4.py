class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False

    def borrow(self):
        self.is_borrowed = True
        print(self.title, "Has been borrowed")

    def return_book(self):
        self.is_borrowed = False
        print(self.title, "Has been returned")

book1 = Book("Harry Potter,J.K Rowling")
book2 = Book("Matilda ,Ronald Dhal")
book3 = Book("The Good Girl's Guide To Murdrer, Holly Jackson")

print(book1.is_borrowed)
print(book2.is_borrowed)
print(book3.is_borrowed)