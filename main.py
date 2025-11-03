# main.py
def main():
  print("Hello, World!")
  # 집합 생성
  fruit_basket = {"apple", "banana", "orange"}
  print(fruit_basket)

  # 집합에 요소 추가 및 제거
  fruit_basket.add("grape")
  print(fruit_basket)
  fruit_basket.remove("banana")
  print(fruit_basket)

  # 비트 연산자
  # 비트 보는법: 1은 0001, 3은 0011, 5는 0101 등으로 10진수를 2진수로 변환하여 생각
  result = 5 & 3  # AND: 두 비트가 모두 1일 때 1
  print(f"5 & 3 = {result}")  # 1

  result = 5 | 3  # OR: 하나라도 1이면 1
  print(f"5 | 3 = {result}")  # 7

  result = 5 ^ 3  # XOR: 두 비트가 다를 때 1
  print(f"5 ^ 3 = {result}")  # 6

  result = 5 << 1  # 왼쪽 시프트: 비트를 왼쪽으로 이동
  print(f"5 << 1 = {result}")  # 10

  result = 5 >> 1  # 오른쪽 시프트: 비트를 오른쪽으로 이동
  print(f"5 >> 1 = {result}")  # 2

  # split()
  # 문자열을 특정 구분자를 기준으로 나누어 리스트로 반환
  text = "Hello World! How are you?"
  words = text.split()  # 기본 구분자는 공백
  print(words)  # ['Hello', 'World!', 'How', 'are', 'you?']

  # slicing
  # 문자열에서 특정 부분을 추출
  text = "Hello, World!"
  print(text[0:5])  # 'Hello'
  print(text[7:])   # 'World!'
  print(text[:5])  # 'World!'
  print(text[7:12])  # 'World'
  print(text[::2])  # 'Hlo ol!'

  # 리스트 슬라이싱
  numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
  print(numbers[2:5])  # [2, 3, 4]
  print(numbers[:4])   # [0, 1, 2, 3]
  print(numbers[5:])   # [5, 6, 7, 8, 9]
  print(numbers[::3])  # [0, 3, 6, 9]

  # 문자열 포맷팅
  # 문자열 내에 특정 값을 삽입. % 연산자, str.format(), f-string 등이 있음
  name = "Alice"
  age = 30
  # % 연산자
  formatted_str1 = "My name is %s and I am %d years old." % (name, age)
  print(formatted_str1)

  # map()
  # 리스트의 각 요소에 함수를 적용하여 새로운 리스트 생성
  # 원본 데이터를 변경하지 않고 새로운 데이터를 생성
  numbers = [1, 2, 3, 4, 5]
  add_ten = map(lambda x: x + 10, numbers)
  print(list(add_ten))  # [11, 12, 13, 14, 15]

  # 기본 매개변수
  def func(num1, num2 = 2):
      print('a =', num1, 'b =', num2)
  func(20)

  # 클래스와 인스턴스
  class CharClass:
    a = ['Seoul', 'Busan', 'Incheon']
  char_instance = CharClass()
  str01 = ''
  for i in char_instance.a:
    str01 = str01 + i[0]
  print(str01)


if __name__ == "__main__":
  main()
