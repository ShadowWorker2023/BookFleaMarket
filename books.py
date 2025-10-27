import requests


class Book:
    def __init__(self, in_isbn=None):
        self.name = None
        self.isbn = in_isbn
        self.author = None
        self.genre = None
        self.language = None
        self.coin_cost = None
        self.annotation = ''
        self.user_discription = ''

    def __str__(self):
        return f'Книга "{self.name}" ({self.isbn}). Жанр: {self.genre}. Стоимость: {self.coin_cost}.'

    def searchBookInfo(self):
        # isbn10 = "0441172717"
        # isbn13 = "978-0441172719"
        # search in GoogleBooks
        answer = None
        try:
            answer = requests.get(
                f"https://www.googleapis.com/books/v1/volumes?q=isbn:{self.isbn}", timeout=1)
            answer.raise_for_status()
        except requests.exceptions.HTTPError as errh:
            print("HTTP Error")
            print(errh.args[0])
        except requests.exceptions.ReadTimeout as errrt:
            print("Time out")
        except requests.exceptions.ConnectionError as conerr:
            print("Connection error")
        except requests.exceptions.RequestException as errex:
            print("Exception request")
        # print(answer.raise_for_status())
        if answer:
            if answer.status_code == 200:
                response = answer.json()
                if response.get('totalItems'):
                    book_info = response.get('items')[0].get('volumeInfo')
                    self.genre = book_info.get('categories')
                    self.language = book_info.get('language')
                    self.name = book_info.get('title')
                    self.author = book_info.get('authors')
                    self.annotation = book_info.get('description')

    def convertISBN13toISBN10(self, isbn13=None):
        if not isbn13:
            isbn13 = self.isbn
        # Проверьте, что ISBN-13 имеет 13 символов
        if len(isbn13) != 13 or not isbn13.isdigit():
            raise ValueError("ISBN-13 должен содержать 13 цифр.")
        # Извлекаем последние 10 цифр из ISBN-13
        isbn10 = isbn13[-10:]
        # Рассчитываем контрольную цифру для ISBN-10
        total = 0
        for i in range(10):
            total += (i + 1) * int(isbn10[i])
        remainder = total % 11
        if remainder == 10:
            isbn10 += 'X'  # Контрольная цифра 'X' для 10
        else:
            isbn10 += str(remainder)
        return isbn10

    def convertISBN10toISBN13(self, isbn10):
        # Убедимся, что ISBN-10 корректный
        if len(isbn10) != 10 or not (isbn10[:-1].isdigit() and (isbn10[-1].isdigit() or isbn10[-1] == 'X')):
            raise ValueError("Некорректный ISBN-10")
        # Добавляем префикс "978"
        isbn13 = "978" + isbn10[:-1]
        # Вычисляем контрольную цифру для ISBN-13
        total = 0
        for i in range(12):
            if i % 2 == 0:
                total += int(isbn13[i])  # четные позиции
            else:
                total += 3 * int(isbn13[i])  # нечетные позиции
        check_digit = (10 - (total % 10)) % 10
        isbn13 += str(check_digit)
        return isbn13


if __name__ == '__main__':
    # 9785171479787
    test_book = Book('9780441172719')
    # print(test_book.name)
    test_book.searchBookInfo()
    # print(test_book.convertISBN10toISBN13('0441172717'))
    print(test_book)
