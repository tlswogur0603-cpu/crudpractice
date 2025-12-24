import os

filename = "practice.txt"

print("=== CRUD 연습 프로그램 ===")

# [Create/Update] 사용자로부터 입력을 받아 파일에 저장합니다.
content = input("파일에 기록할 내용을 입력하세요: ")

with open(filename, "w", encoding="utf-8") as f:
    f.write(content)
print(f"\n[성공] '{filename}' 파일에 저장되었습니다.")

# [Read] 저장된 내용을 다시 읽어와서 출력합니다.
if os.path.exists(filename):
    with open(filename, "r", encoding="utf-8") as f:
        data = f.read()
        print(f"[조회] 파일 내용: {data}")

# [Delete] 원한다면 파일을 삭제하는 코드를 추가할 수 있습니다.
# os.remove(filename)