# x = 10


# def get_x() :
#  return x


# def set_x(new_value) :
#  x = new_value
#  print('x set to', x)


# print( 'x =', get_x() )
# set_x(20)
# print( 'x =', get_x() )




def main() :
  lam1 = lambda x : print (x) # 1am1 = (x) => print(x)
  lam1 ( 'Hello')
  lam2 = lambda x, y : print(x, y)
  lam2 (10, 20)
  lam3 = lambda: print("No params")
  lam3()

if __name__ == "__main__" : main()