money = 6234598
# แลกเงินแบงค์ 1000, 500, 100, 50, 20, 10, 5, 2, 1 ได้เท่าไหร่
bank1000 = money // 1000
money -= money - (bank1000 * money)
print ("Bank1000: ", bank1000)

bank500 = bank1000 // 500
money -= money - (bank500 * money)
print ("Bank500: ", bank500)

bank100 = bank500 // 100
money -= money - (bank100 * money)
print ("Bank100: ", bank100)

bank50 = bank100 // 50
print ("Bank50: ", bank50)
money -= money - (bank50 * money)

bank20 = bank50 // 20
print ("Bank20: ", bank20)
money -= money - (bank20 * money)

bank10 = bank20 // 10
print ("Bank10: ", bank10)
money -= money - (bank10 * money)

bank5 = bank10 // 5
print ("Bank5: ", bank5)
money -= money - (bank5 * money)

bank2 = bank5 // 2
print ("Bank2: ", bank2)
money -= money - (bank2 * money)

bank1 = bank2 // 1
print ("Bank1: ", bank1)
money -= money - (bank1 * money)