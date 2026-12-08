arr = list(map(int, input("Enter numbers: ").split()))
# Input: 10 20 30 -> [10, 20, 30]

sum = 0
mean = median = mode = 0
n = len(arr)

for i in range(0,len(arr)):
  sum = sum + arr[i]
mean = sum/n

for i in range(1,len(arr)):
  temp = arr[i]
  j = i - 1
  while(j >= 0 and arr[j]>temp):
    arr[j+1] = arr[j]
    j = j - 1
  arr[j+1] = temp

if(n%2 != 0):
  median = arr[n//2]
else:
  median = (arr[n//2] + arr[n//2-1])/2

max_count = 0
mode = 0

for i in range(0,len(arr)):
  count = 0
  for j in range(i+1,len(arr)):
    if(arr[i] == arr[j]):
      count += 1
  if(max_count < count):
    max_count = count
    mode = arr[i]


print("Mean : ",mean)
print("Median : ",median)
print("Mode : ",mode)

