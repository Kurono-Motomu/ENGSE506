money = 6234598
# แลกเงินแบงค์ 1000, 500, 100, 50, 20, 10, 5, 2, 1 ได้เท่าไหร่

bank1000 = money // 1000
money %= 1000
print("Bank1000:", bank1000)

bank500 = money // 500
money %= 500
print("Bank500:", bank500)

bank100 = money // 100
money %= 100
print("Bank100:", bank100)

bank50 = money // 50
money %= 50
print("Bank50:", bank50)

bank20 = money // 20
money %= 20
print("Bank20:", bank20)

bank10 = money // 10
money %= 10
print("Bank10:", bank10)

bank5 = money // 5
money %= 5
print("Bank5:", bank5)

bank2 = money // 2
money %= 2
print("Bank2:", bank2)

bank1 = money // 1
money %= 1
print("Bank1:", bank1)