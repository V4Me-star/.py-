class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def display_info(self):
        print(f"Title: {self.title}, Author: {self.author}, Pages: {self.pages}")

class EBook(Book):
    def __init__(self, title, author, pages, file_format):
        super().__init__(title, author, pages)
        self.file_format = file_format

    def display_info(self):
        super().display_info()
        print(f"File Format: {self.file_format}")

book1 = Book("Blossoms of the Savannah", "Wendy", 62)
book2 = EBook("Dune", "Frank Herbert", 658, "PDF")

book1.display_info()
book2.display_info()

class Car:
    def move(self):
        print("Drive")

class Plane:
    def move(self):
        print("Fly")

my_car = Car()
my_plane = Plane()

my_car.move()
my_plane.move()
