class Author:
    def __init__(self, name):
        self.name = name
        self._contracts = []

    def contracts(self):
        return self._contracts

    def books(self):
        return [contract.book for contract in self._contracts]

    def sign_contract(self, book, date, royalties):
        if not isinstance(book, Book):
            raise Exception("book must be an instance of Book")
        
        contract = Contract(self, book, date, royalties)
        return contract

    def total_royalties(self):
        return sum(contract.royalties for contract in self._contracts)


class Book:
    def __init__(self, title):
        self.title = title
        self._contracts = []

    def contracts(self):
        return self._contracts

    def authors(self):
        return [contract.author for contract in self._contracts]


class Contract:
    all = []  # Liste de tous les contrats

    def __init__(self, author, book, date, royalties):
        if not isinstance(author, Author):
            raise Exception("author must be an instance of Author")
        if not isinstance(book, Book):
            raise Exception("book must be an instance of Book")
        if not isinstance(date, str):
            raise Exception("date must be a string")
        if not isinstance(royalties, int):
            raise Exception("royalties must be an integer")

        self.author = author
        self.book = book
        self.date = date
        self.royalties = royalties

        Contract.all.append(self)
        author._contracts.append(self)
        book._contracts.append(self)

    @classmethod
    def contracts_by_date(cls, date):
        """Retourne tous les contrats pour une date donnée"""
        return [contract for contract in cls.all if contract.date == date]


if __name__ == "__main__":
    author1 = Author("George Orwell")
    author2 = Author("J.K. Rowling")
    
    book1 = Book("1984")
    book2 = Book("Animal Farm")
    book3 = Book("Harry Potter")
    
    
    contract1 = author1.sign_contract(book1, "1949-06-08", 15)
    contract2 = author1.sign_contract(book2, "1945-08-17", 10)
    contract3 = author2.sign_contract(book3, "1997-06-26", 20)
    
   
    print("=== Tests ===")
    print(f"Contrats d'Author 1: {len(author1.contracts())}")
    print(f"Livres d'Author 1: {[book.title for book in author1.books()]}")
    print(f"Total royalties Author 1: {author1.total_royalties()}")
    print(f"Auteurs de Book 1: {[author.name for author in book1.authors()]}")
    print(f"Contrats pour 1949-06-08: {len(Contract.contracts_by_date('1949-06-08'))}")
