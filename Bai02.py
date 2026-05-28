# def main ():
#     branch_count = int(input("Nhập số lượng chi nhánh: "))
#     class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))

#     total_students = 0 #Do khai báo tổng số lượng học viên ở ngoài vòng lặp, nên nó sẽ cộng dồn, nên khai báo ở vòng lặp ngoài của từng chi nhánh

#     for branch in range(1, branch_count + 1):
#         print(f"\nChi nhánh {branch}")
    
#         for classroom in range(1, class_count + 1):
#             student_count = int(input(f"Nhập số học viên lớp {classroom}: "))
#             total_students += student_count
        
#         print(f"Chi nhánh {branch}: {total_students} học viên")
def main ():
    branch_count = int(input("Nhập số lượng chi nhánh: "))
    class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))


    for branch in range(1, branch_count + 1):
        print(f"\nChi nhánh {branch}")
        total_students = 0 #Do khai báo tổng số lượng học viên ở trong vòng lặp sẽ không có trường hợp cộng dồn nữa
        for classroom in range(1, class_count + 1):
            student_count = int(input(f"Nhập số học viên lớp {classroom}: "))
            total_students += student_count
        
        print(f"Chi nhánh {branch}: {total_students} học viên")
if __name__ == "__main__":
    main()