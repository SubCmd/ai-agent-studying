# User 클래스를 만드세요. name, email 속성을 가지고,
# introduce() 메서드는 "안녕하세요, 저는 {name}입니다."를 반환합니다.


class User:
    def __init__(self, name, email):
        self.name = (name,)
        self.email = email

    def introduce(self):
        return f"안녕하세요, 저는 {self.name}입니다."


u = User("ted", "ted@gm.com")
print(u.introduce())
