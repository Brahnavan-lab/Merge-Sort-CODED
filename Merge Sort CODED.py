list = [9,4,3,7,1]
#Divide
def merge_sort(list):
    if len(list) > 1:
        midpoint = len(list)//2
        left = list[:midpoint]
        right = list[midpoint:]
        #print("The left half of the list is",left)
        #print("The right half of the list is",right)
        merge_sort(left)
        merge_sort(right)
        #Conquer
        i=j=k=0
        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                list[k] = left[i]
                i+=1
                k+=1
            else:
                list[k] = right[j]
                j+=1
                k+=1
        while i < len(left):
            list[k] = left[i]
            i+=1
            k+=1
        while j < len(right):
            list[k] = right[i]
            j+=1
            k+=1
merge_sort(list)
print(list)
