def maximum(numbers):
    max1=numbers[0]
    for num in numbers :
      if num >max1:
         max1=num 

    return max1    





def minimum(numbers):
   min1=numbers[0]
   for num in numbers:
      if num < min1:
         min1=num
   return min1
     
numbers=[4,6,2,1,9,63,-134,566]
print("Maximumnumber is :",maximum(numbers))
print ("Minimumnumber is :",minimum(numbers))