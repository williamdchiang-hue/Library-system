class Book:
    def __init__(self, title):
        self.title = title
        self.avaliable = True
        
    def borrow(self):
        if self.avaliable:
            self.avaliable: False
            print(self.title, "has been borrowed.")
        else:
            print(self.titlte, "is not avalible")
            
    def return_book(self):
        if not self.avaliable:
            self.avaliable = True
            print(self.title, "has been returned")
            
        else:
            print(self.title, "was not borrowed")
            
            
book1 = Book("Harry Potter")
book2 = Book("Spider man")
book3 = Book("The maze runner")

book1.borrow()
book1.borrow()
book1.return_book()
book1.borrow()