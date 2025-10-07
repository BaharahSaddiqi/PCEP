your_word=input("Please inter your kommand   :")
while your_word=="Help":
   user_inter=input ("please choise your command  :\n Start : \n Stop : \n quite: \n")
   if user_inter=="Start":
      print("to start car")
      break
   elif user_inter=="Stop":
      print("to stop the car")
      break
   elif user_inter=="quite":
      print("to quite the ca r ")   
      break
else :
   print ("you have enterd the wrong word")   