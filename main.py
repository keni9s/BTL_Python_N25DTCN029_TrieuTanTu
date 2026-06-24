from book import Book
from student import Student
from library import Library

def menu():
    print(""" 

========== LIBRARY MANAGEMENT ==========

1. Add Book
2. View Books
3. Search Book
4. Delete Book
5. Add Student
6. View Students
7. Search Student
8. Delete Student
9. Borrow Book
10. Return Book
0. Exit
 """)

# Quản lý sách
def add_book(library):        
    while True:
        add_book_id = input("Nhập vào mã sách: ").strip().upper()
        if not add_book_id:
            print("Mã sách không được bỏ trống!")
            continue

        if library.find_book(add_book_id) is not None:
            print("Mã sách đã tồn tại!")
            continue
        break

    while True:
        add_title = input("Nhập vào tên sách: ").strip().title()
        if not add_title:
            print("Tên sách không được bỏ trống!")
            continue
        break

    while True:
        add_author = input("Nhập vào tên tác giả: ").strip().title()
        if not add_author:
            print("Tên tác giả không được bỏ trống!")
            continue
        break

    while True:
        add_qly = input("Nhập vào số lượng: ")
        if not add_qly:
            print("Số lượng không được bỏ trống!") 
            continue

        try:
            add_qly = int(add_qly)

            if add_qly < 0:
                print("Số lượng không được âm!")
                continue

            break
        except ValueError:
            print("Số lượng không hợp lệ!")
            continue

    new_book = Book(add_book_id, add_title, add_author, add_qly)
    library.add_book(new_book) # Gọi phương thức thêm vào danh sách
    print("Thêm sách thành công!")

def display_books(library):
    if not library.books:
        print("Chưa có dữ liệu!")
        return 

    print("--- Danh sách sách ---")  
    for book in library.books:
        print(f"{book.id} | {book.title} | {book.author} | {book.quantity}")

def search_book(library):
    if not library.books:
        print("Chưa có dữ liệu!")
        return 
    
    while True:
        search_id = input("Nhập vào mã sách cần tìm: ").strip().upper()
        if not search_id:
            print("Mã sách không được bỏ trống!")
            continue

        found_book = library.find_book(search_id)
        if found_book is not None:
            print("Đã tìm thấy sách:")
            found_book.show_info()
            break
        else:
            print("Không tìm thấy sách!")
            break
            
def delete_book(library):
    if not library.books:
        print("Chưa có dữ liệu!")
        return  
    
    while True:
        del_id = input("Nhập vào mã sách cần xóa: ").strip().upper()
        if not del_id:
            print("Mã sách không được bỏ trống!")
            continue

        found_book = library.delete_book(del_id)
        if found_book:
            print("Xóa thành công!")
            break
        else:
            print("Không tìm thấy mã sách!")
            break

# Quản lý sinh viên
def add_student(library):
    while True:
        add_student_id = input("Nhập vào mã sinh viên: ").strip().upper()
        if not add_student_id:
            print("Mã sách không được bỏ trống!")
            continue

        if library.find_student(add_student_id) is not None:
            print("Mã sinh viên đã tồn tại!")
            continue
        break

    while True:
        add_name = input("Nhập vào tên sinh viên: ").strip().title()
        if not add_name:
            print("Tên sinh viên không được bỏ trống!")
            continue
        break

    while True:
        add_class_name = input("Nhập vào tên lớp: ").strip()
        if not add_class_name:
            print("Tên lớp không được bỏ trống!")
            continue
        break

    new_std = Student(add_student_id, add_name, add_class_name)
    library.add_student(new_std)
    print("Thêm sinh viên thành công!")

def display_students(library):
    if not library.students:
        print("Chưa có dữ liệu!")
        return
    
    print("--- Danh sách sinh viên ---")
    for std in library.students:
        print(f"{std.id} | {std.name} | {std.class_name}")

def search_student(library):
    if not library.students:
        print("Chưa có dữ liệu!")
        return
    
    while True:
        search_id = input("Nhập vào id cần tìm kiếm: ").strip().upper()
        if not search_id:
            print("Mã sinh viên không được bỏ trống!")
            continue

        found_std = library.find_student(search_id)
        if found_std is not None:
            print("Đã tìm thấy sách:")
            found_std.show_info()
            break
        else:
            print("Không tìm thấy sinh viên!")
            break

def delete_student(library):
    if not library.students:
        print("Chưa có dữ liệu!")
        return  
    
    while True:
        del_id = input("Nhập vào mã sinh viên cần xóa: ").strip().upper()
        if not del_id:
            print("Mã sinh viên không được bỏ trống!")
            continue

        found_std = library.delete_student(del_id)
        if found_std:
            print("Xóa thành công!")
            break
        else:
            print("Không tìm thấy mã sách!")
            break

def borrowing_book(library):
    if not library.books:
        print("Chưa có dữ liệu!")
        return 
    
    if not library.students:
        print("Chưa có dữ liệu!")
        return

    while True:
        borrow_std_id = input("Nhập mã sinh viên: ").strip().upper()
        if not borrow_std_id: 
            print("Mã sinh viên không được bỏ trống!")
            continue
        
        found_std = library.find_student(borrow_std_id)
        if found_std:
            break
        print("Không tìm thấy sinh viên!")

    while True:
        borrow_book_id = input("Nhập mã sách muốn mượn: ").strip().upper()
        if not borrow_book_id: 
            print("Mã sách không được bỏ trống!")
            continue
        
        # Kiểm tra xem có sách không
        book = library.find_book(borrow_book_id)
        if not book:
            print("Không tìm thấy mã sách!")
            continue
            
        # Kiểm tra số lượng
        if library.borrow_book(borrow_book_id):
            print(f"Mượn sách '{book.title}' thành công!")
            break
        else:
            print("Rất tiếc, sách này đã hết hàng!")
            break

def returning_book(library):
    if not library.books:
        print("Chưa có dữ liệu!")
        return 
    
    if not library.students:
        print("Chưa có dữ liệu!")
        return

    while True:
        return_std_id = input("Nhập mã sinh viên: ").strip().upper()
        if not return_std_id: 
            print("Mã sinh viên không được bỏ trống!")
            continue
        
        found_std = library.find_student(return_std_id)
        if found_std:
            break
        print("Không tìm thấy sinh viên!")

    while True:
        return_book_id = input("Nhập mã sách muốn trả: ").strip().upper()
        if not return_book_id: 
            print("Mã sách không được bỏ trống!")
            continue
        
        # Kiểm tra xem có sách không
        book = library.find_book(return_book_id)
        if not book:
            print("Không tìm thấy mã sách!")
            continue
            
        if library.return_book(return_book_id):
            print(f"Trả sách '{book.title}' thành công!")
            break
          
    

def main():
    library = Library() 
    while True:
        menu()
        choice = input("Chọn chức năng: ")

        match choice:
            case "1":
                add_book(library)
            case "2":
                display_books(library)
            case "3":
                search_book(library)
            case "4":
                delete_book(library)
            case "5":
                add_student(library)
            case "6":
                display_students(library)
            case "7":
                search_student(library)
            case "8":
                delete_student(library)
            case "9":
                borrowing_book(library)
            case "10":
                returning_book(library)
            case "0":
                print("Thoát chương trình!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()