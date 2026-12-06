#!/opt/homebrew/bin/python3

# looks like we need to do various matching for patterns across a 2d grid
# and that means we need a 2d array -- or apparently nested lists in Python to do it the Pythonic way
# and we need to populate that from an external source file

with open("input/input_day03.txt", "r") as file:
    row_count = sum(1 for line in file)
    file.seek(0)
    col_count = len(file.readline().strip())
    print(
        "This map has "
        + str(row_count)
        + " rows and "
        + str(col_count)
        + " columns in it."
    )
    importedMap = [[0 for _ in range(col_count)] for _ in range(row_count)]
    file.seek(0)
    for r, rowText in enumerate(file):
        for c, thisChar in enumerate(rowText.strip()):
            importedMap[r][c] = thisChar

# that gets our map loaded into a list of lists so we can treat it like a 2d array, now to work on that instead of reading file every time

squareCount = 0

# iterate through the rows
for r, row in enumerate(importedMap):
    # then the cells within the rows
    for c, cellValue in enumerate(row):
        # if we find a character match, this is our new anchor point, and we will ignore anything above or left of it
        if cellValue == "#":
            # anchor point found, this is importedMap[r][c]
            anchorCell = (
                r,
                c,
            )  # maybe having this will make it easier to read through the loop
            matchedXs = None
            matchedXs = []  # this is our array of X values for the current row
            for x, checkedX in enumerate(row):
                if (
                    x <= c
                ):  # in other words, we don't care about anything left of this cell because we would have already found it, and we don't want special logic for the first match; that's the anchor!
                    continue
                else:
                    if checkedX == "#":
                        matchedXs.append(
                            x
                        )  # we found a match further down the row, so this is a potential square for a corner, but there may be more on top of this
            # now that we have our possible top corners of squares from this anchor point, we need to see if there are corners available the same distince going down
            # these are squares, not rectangles, so they have to be the same height as width... which actually makes this easier than I was making it
            for cornerTest in matchedXs:
                offset = cornerTest - c  # c is our anchor point
                if r + offset >= len(importedMap):
                    # we'd have to go outside the array, and that's not possible
                    continue
                if (
                    importedMap[r + offset][c] == "#"
                    and importedMap[r + offset][cornerTest] == "#"
                ):
                    squareCount += 1

print("Using the input file, we found " + str(squareCount) + " squares!")
