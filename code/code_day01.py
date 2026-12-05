#!/opt/homebrew/bin/python3

# wanting to try to solve by using a list of tuples... we'll see if this works
allValues = {}

with open("input/input_day01.txt", "r") as file:
    for line in file:
        thisVal = line.strip()
        if thisVal not in allValues:
            print("adding key:value pair to allValues for key " + thisVal)
            allValues[thisVal] = 1
        else:
            print(
                "found key:value pair match in allValues for key "
                + str(thisVal)
                + ", so we're incrementing its value"
            )
            allValues[thisVal] = int(allValues[thisVal]) + 1
            print(
                "we now have "
                + str(allValues[thisVal])
                + " instances of key "
                + str(thisVal)
                + " in the input"
            )

sortedValues = dict(sorted(allValues.items(), key=lambda item: item[1], reverse=True))
print(sortedValues)

lazyAnswer = (
    int(list(sortedValues.keys())[0])
    * int(list(sortedValues.keys())[1])
    * int(list(sortedValues.keys())[2])
)
print("the product of the three most common item codes is: " + str(lazyAnswer))

print(list(sortedValues.keys())[-1])
print(list(sortedValues.keys())[-2])
print(list(sortedValues.keys())[-3])
lazierAnswer = (
    int(list(sortedValues.keys())[-1])
    * int(list(sortedValues.keys())[-2])
    * int(list(sortedValues.keys())[-3])
)
print("the product of the three least common item codes is: " + str(lazierAnswer))
