def sortList(myList):
        tempList = []
        # using dictionary to keep track of number of duplicates
        duplicateCount = {}
        
        for item in myList:
            if item in tempList:
                # adds first value to duplicate count or increases count
                duplicateCount.setdefault(item, 0)
                duplicateCount[item] += 1
            else:
                # inserts item into updated list at the sorted position
                check = False
                for i in range(len(tempList)):
                    if item < tempList[i]:
                        tempList.insert(i, item)
                        check = True
                        break
                if check == False:
                    tempList.append(item)

        for k, v in duplicateCount.items():
            print(f"There were {v} duplicates of {k}.")

        print("\nOriginal list:")
        print(myList)
        print("\nSorted list with duplicates removed:")
        print(tempList)

def main():

    myList = [10, 12, 10, 19, 5, 5, 85, 33, 12, 5, 19, 5, 85, 85]

    sortList(myList)

# print original list, values and counts of removed values, and edited list
# edited list deduplicates and sorts

if __name__ == "__main__":
    main()