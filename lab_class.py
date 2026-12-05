class LibraryItem:
    def __init__(self, title, item_id, publisher):
        self.title = title
        self.item_id = item_id
        self.publisher = publisher
        self.available = True

    def display_details(self):
        print(f"Title: {self.title}")
        print(f"Item ID: {self.item_id}")
        print(f"Publisher: {self.publisher}")

    def check_availability(self):
        status = "Available" if self.available else "Checked out"
        print(f"Availability: {status}")


class Book(LibraryItem):
    def __init__(self, title, item_id, publisher, author, number_of_pages):
        super().__init__(title, item_id, publisher)
        self.author = author
        self.number_of_pages = number_of_pages

    def display_book_detail(self):
        print("Book details")
        self.display_details()
        print(f"Author: {self.author}")
        print(f"Number of pages: {self.number_of_pages}")


class Magazine(LibraryItem):
    def __init__(self, title, item_id, publisher, issue_number, publication_month):
        super().__init__(title, item_id, publisher)
        self.issue_number = issue_number
        self.publication_month = publication_month

    def display_magazine_details(self):
        print("Magazine details")
        self.display_details()
        print(f"Issue number: {self.issue_number}")
        print(f"Publication month: {self.publication_month}")


# 1 book 1 magazine, show.
book = Book(
    title="The Secret Garden",
    item_id="B-101",
    publisher="Frederick A. Stokes Company",
    author="Frances Hodgson Burnett",
    number_of_pages=331,
)
magazine = Magazine(
    title="National Geographic",
    item_id="M-202",
    publisher="National Geographic Society",
    issue_number=6,
    publication_month="June",
)

book.display_book_detail()
book.check_availability()
print()
magazine.display_magazine_details()
magazine.check_availability()
