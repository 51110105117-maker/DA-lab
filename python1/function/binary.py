def binary_search(arr, search, s, l):

    if s>l:
        return 'not found'
    mid = (s+l)//2
    if search == arr[mid]:
        return mid 

    elif search<arr[mid]:
        binary_search(arr, search, s, mid-1)
    else:
        binary_search(arr, search, mid-1, l)


arr=eval(input('enetr the starting element'))
print(arr)

search = int(input('eneter the element to be search:'))
s=0
l=len(arr)-1

pos = binary_search(arr, search, s, l)

if pos !='not found':
    print(f'element {search} found at position ={pos}')
else:
    print('element not found')