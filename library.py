class Library:
    def __init__(self):
        # Lưu trữ danh sách các đối tượng Book và Student
        self.books = []
        self.students = []

    # --- Quản lý Sách ---
    def add_book(self, book):
        self.books.append(book)

    def find_book(self, book_id):
        # Trả về đối tượng sách nếu tìm thấy, nếu không trả về None
        for book in self.books:
            if book.id == book_id:
                return book
        return None

    def delete_book(self, book_id):
        book = self.find_book(book_id)
        if book:
            self.books.remove(book)
            return True
        return False

    # --- Quản lý Sinh viên ---
    def add_student(self, student):
        self.students.append(student)

    def find_student(self, student_id):
        for student in self.students:
            if student.id == student_id:
                return student
        return None

    def delete_student(self, student_id):
        student = self.find_student(student_id)
        if student:
            self.students.remove(student)
            return True
        return False

    # --- Logic Mượn/Trả (Sử dụng tính Đóng gói của đối tượng) ---
    def borrow_book(self, book_id):
        book = self.find_book(book_id)
        if book and book.quantity > 0:
            book.quantity -= 1 # Gọi setter để giảm, tự động kiểm tra logic
            return True
        return False

    def return_book(self, book_id):
        book = self.find_book(book_id)
        if book:
            book.quantity += 1 # Gọi setter để tăng
            return True
        return False