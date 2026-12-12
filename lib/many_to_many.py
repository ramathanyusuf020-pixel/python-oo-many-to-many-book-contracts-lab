class ContractValidationError(TypeError):
    """Raised when a Contract property has an invalid type."""


class Author:
    """An author who can have contracts for one or more books."""

    all = []

    def __init__(self, name):
        self.name = name
        Author.all.append(self)

    def contracts(self):
        """Return every contract belonging to this author."""
        return [contract for contract in Contract.all if contract.author is self]

    def books(self):
        """Return every book for which this author has a contract."""
        return [contract.book for contract in self.contracts()]

    def sign_contract(self, book, date, royalties):
        """Create and return a contract between this author and a book."""
        return Contract(self, book, date, royalties)

    def sign_contracts(self, book, date, royalties):
        """Alias for sign_contract, matching the README method name."""
        return self.sign_contract(book, date, royalties)

    def total_royalties(self):
        """Return the sum of royalties earned across this author's contracts."""
        return sum(contract.royalties for contract in self.contracts())


class Book:
    """A book that can be associated with authors through contracts."""

    all = []

    def __init__(self, title):
        self.title = title
        Book.all.append(self)

    def contracts(self):
        """Return every contract associated with this book."""
        return [contract for contract in Contract.all if contract.book is self]

    def authors(self):
        """Return every author with a contract for this book."""
        return [contract.author for contract in self.contracts()]


class Contract:
    """A link between an author and a book, including date and royalties."""

    all = []

    def __init__(self, author, book, date, royalties):
        self.author = author
        self.book = book
        self.date = date
        self.royalties = royalties
        Contract.all.append(self)

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, value):
        if not isinstance(value, Author):
            raise ContractValidationError("author must be an instance of Author")
        self._author = value

    @property
    def book(self):
        return self._book

    @book.setter
    def book(self, value):
        if not isinstance(value, Book):
            raise ContractValidationError("book must be an instance of Book")
        self._book = value

    @property
    def date(self):
        return self._date

    @date.setter
    def date(self, value):
        if not isinstance(value, str):
            raise ContractValidationError("date must be an instance of str")
        self._date = value

    @property
    def royalties(self):
        return self._royalties

    @royalties.setter
    def royalties(self, value):
        if not isinstance(value, int):
            raise ContractValidationError("royalties must be an instance of int")
        self._royalties = value

    @classmethod
    def contracts_by_date(cls, date):
        """Return all contracts that have the specified date."""
        if not isinstance(date, str):
            raise ContractValidationError("date must be an instance of str")
        return [contract for contract in cls.all if contract.date == date]