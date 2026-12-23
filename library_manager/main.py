from models import Book, Member, Magazine, DVD

python_book = Book("Python 101", 1, "A. Rao")
c_plus_plus_book = Book("C++ 101", 1, "A. Rao")
magazine = Magazine("Python 101", 1, "MK News", 1)
python_dvd = DVD("Python 101", 1, "Airtribe", 120)
java_dvd = DVD("Java 101", 1, "Airtribe", 90)

alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)


# 1. Borrowing with error handling
try:
    alice.borrow(python_book)
    print("Alice borrowed:", python_book.describe())
    bob.borrow(python_book)
except ValueError as e:
    print("Could not borrow:", e)


# 2. TODO: trigger the borrow-limit error and the not-borrowed error, catching each
try:
    bob.borrow(c_plus_plus_book)
    print("bob borrowed:", c_plus_plus_book.describe())
    bob.borrow(magazine)
    print("bob borrowed:", magazine.describe())
    bob.borrow(python_dvd)
    print("bob borrowed:", python_dvd.describe())
    bob.borrow(java_dvd)
    print("bob borrowed:", java_dvd.describe())
except ValueError as e:
    print("Could not borrow:", e)


# 3. Polymorphism: one loop, no type checks
items = [
    python_book,
    c_plus_plus_book,
    magazine,
    python_dvd,
    java_dvd,
]
for item in items:
    print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))


# 4. Class attribute shared by all objects
print("Total items created:", Book.total_items)
