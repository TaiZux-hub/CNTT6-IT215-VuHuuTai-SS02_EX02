"""
1. Endpoint hiện tại trong source code là gì?
Endpoint đang có: GET /student
2. Vì sao khi gọi GET /students lại bị lỗi 404 Not Found?
Vì trong code không có endpoint /students
Chỉ có /student nên gọi /students sẽ không match route → FastAPI trả về 404
3. Vì sao tên endpoint /student chưa phù hợp với yêu cầu lấy danh sách sinh viên?
/student là dạng số ít, thường dùng cho 1 sinh viên
Nhưng yêu cầu là lấy danh sách sinh viên → phải dùng số nhiều: /students
REST API chuẩn:
/student → 1 đối tượng
/students → collection (danh sách)
4. Vì sao dòng return students[0] chưa đúng với yêu cầu nghiệp vụ?
students[0] chỉ trả về 1 sinh viên đầu tiên
Không trả về toàn bộ danh sách sinh viên
Nghiệp vụ yêu cầu: lấy danh sách → phải return students
5. API đúng theo yêu cầu khách hàng nên có đường dẫn là gì?
Đúng RESTful endpoint:
GET /students → lấy toàn bộ danh sách sinh viên

 """



from fastapi import FastAPI

app = FastAPI()
students = [
{"id": 1, "name": "An"},
{"id": 2, "name": "Binh"},
{"id": 3, "name": "Cuong"},
]
@app.get("/students")
def get_student():
    return students