import json
from datetime import datetime

class Book:
    def __init__(self, book_id, title, author, year, is_borrowed=False):
        self.id = book_id
        self.title = title
        self.author = author
        self.year = year
        self.is_borrowed = is_borrowed

    def print_info(self):
        status = "📕 [выдана]" if self.is_borrowed else "📗 [в библиотеке]"
        print(f"ID: {self.id}")
        print(f"Название: {self.title}")
        print(f"Автор: {self.author}")
        print(f"Год: {self.year}")
        print(f"Статус: {status}")
        print("-" * 40)

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "author": self.author,
            "year": self.year,
            "is_borrowed": self.is_borrowed
        }

class Library:
    def __init__(self):
        self.books = []
        self.filename = "library.json"
        self.load()


    def load(self):
        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                data = json.load(file)
                self.books = [
                    Book(
                        book["id"],
                        book["title"],
                        book["author"],
                        book["year"],
                        book["is_borrowed"]
                    )
                    for book in data
                ]
        except (FileNotFoundError, json.JSONDecodeError):
            self.books = []

    def save(self):
        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump(
                [book.to_dict() for book in self.books],
                file,
                ensure_ascii=False,
                indent=4
            )


    def get_next_id(self):
        if not self.books:
            return 1
        return max(book.id for book in self.books) + 1

    def find_book_by_id(self, book_id):
        for book in self.books:
            if book.id == book_id:
                return book
        return None

    def input_year(self):
        current_year = datetime.now().year

        while True:
            try:
                year = int(input("Год видання: "))
                if 1500 <= year <= current_year:
                    return year
                else:
                    print(f"❌ Введите число от 1500 до {current_year}.")
            except ValueError:
                print("❌ Год должен быть числом.")

    def input_id(self):
        while True:
            try:
                return int(input("Введите ID книги: "))
            except ValueError:
                print("❌ ID должен быть числом.")


    def add_book(self):
        title = input("Название книги: ")
        author = input("Автор: ")
        year = self.input_year()
        new_book = Book(
            self.get_next_id(),
            title,
            author,
            year,
            False
        )
        self.books.append(new_book)
        self.save()
        print("✅ Книгу успешно добавлено!")

    def show_books(self):
        if not self.books:
            print("📭 Библиотека пуста.")
            return

        print("\n1 - Сортировать по названию")
        print("2 - Сортировать по автору")

        choice = input("Ваш выбор: ")

        if choice == "2":
            books = sorted(self.books, key=lambda x: x.author.lower())
        else:
            books = sorted(self.books, key=lambda x: x.title.lower())

        print()

        for book in books:
            book.print_info()

    def delete_book(self):
        book_id = self.input_id()
        book = self.find_book_by_id(book_id)

        if book:
            self.books.remove(book)
            self.save()
            print("✅ Книга была удалена.")
        else:
            print("❌ Книга не найдена.")

    def borrow_book(self):
        book_id = self.input_id()
        book = self.find_book_by_id(book_id)

        if not book:
            print("❌ Книга не найдена.")
            return
        if book.is_borrowed:
            print("❌ Книга уже выдана.")
        else:
            book.is_borrowed = True
            self.save()
            print("✅ Книга издана читателю.")

    def return_book(self):
        book_id = self.input_id()
        book = self.find_book_by_id(book_id)

        if not book:

            print("❌ Книга не найдена.")
            return
        if not book.is_borrowed:
            print("❌ Книга уже находится в библиотеке.")
        else:
            book.is_borrowed = False
            self.save()
            print("✅ Книга возвращена.")

    def search_by_author(self):
        author = input("Введите автора: ").lower()

        found = False

        for book in self.books:
            if author in book.author.lower():
                book.print_info()
                found = True
        if not found:
            print("📭 Книги не найдены.")

    def search_by_keyword(self):
        keyword = input("Введите ключевое слово: ").lower()

        found = False

        for book in self.books:
            if keyword in book.title.lower():
                book.print_info()
                found = True

        if not found:
            print("📭 Книги не найдены.")


def main():
    library = Library()

    while True:
        print("\n--- Библиотека ---")
        print("1. Добавить книгу")
        print("2. Просмотреть все книги")
        print("3. Удалить книгу")
        print("4. Выдать книгу")
        print("5. Вернуть книгу")
        print("6. Поиск за автором")
        print("7. Поиск за ключевым словом")
        print("8. Выйти")

        choice = input("Выберите пункт: ")

        if choice == "1":
            library.add_book()
        elif choice == "2":
            library.show_books()
        elif choice == "3":
            library.delete_book()
        elif choice == "4":
            library.borrow_book()
        elif choice == "5":
            library.return_book()
        elif choice == "6":
            library.search_by_author()
        elif choice == "7":
            library.search_by_keyword()
        elif choice == "8":
            print("👋 До свидания!")
            break

        else:
            print("❌ Неверный пункт меню.")

if __name__ == "__main__":
    main()