

class Position:
    def __init__(self,row:int,col:int):
        self.row:int=row
        self.col:int=col

    def __eq__(self, other):
        if not isinstance(other,Position):
            return False
        return self.row==other.row and self.col==other.col

    def __str__(self):
        return f'({self.row},{self.col})'



# if __name__ == "__main__" :
#     a=Position(15,20)
#     b=Position(10,20)
#     print(a)
#     print(b)
#     if a==b:
#
#         print("is equal")
#     else:
#         print("not equal")