# class Book:
#     def __init__(self, title, author, release_year):
#         self.title = title
#         self.author = author
#         self.release_year = release_year
#
#     def print_book_info(self):
#         print(f"title: {self.title}\nauthor:{self.author}\nrelease_year:{self.release_year}")
#
#     def calc_discount(self):
#         return self.release_year / 200
#
#
#
#
#
#
#
# book1 = Book("1984", "George Orwell", 1949)
# book2 = Book("ბედის ვარსკვლავი", "ვიგაცა",1967)
# book1.print_book_info()
# book2.print_book_info()
# print(book1.calc_discount())
# print(book2.calc_discount())




class Wrumwrum:
    def __init__(self,brand,engine,release_year):
        self.brand = brand
        self.engine = engine
        self.release_year = release_year

    def calculate_gambajeba(self):
        return self.release_year // self.engine * 10



car1 = Wrumwrum("ferrari", 6.0, 2017)
car2 = Wrumwrum("jiguli 0.6", 3.2, 2019)
print("amxela yles gagtxri paich",car1.calculate_gambajeba())
print(car2.calculate_gambajeba())

