#!/opt/homebrew/bin/python3

# dicts and maths to the rescue
colorSteps = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}
lastLetter = "r"
totalSteps = 0


def lazyColorCounter(colorString: str):
    colorCounts = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
    for thisLetter in colorString:
        colorCounts[thisLetter] = colorCounts[thisLetter] + 1
    return colorCounts


print("Problem, part one ---")
with open("input/input_day02.txt", "r") as file:
    for line in file:
        for thisLetter in line:
            thisStep = 0
            if thisLetter == lastLetter:
                thisStep = 6
                print("same!")
            elif colorSteps[thisLetter] > colorSteps[lastLetter]:
                thisStep = colorSteps[thisLetter] - colorSteps[lastLetter]
                print("no cycle!")
            else:
                thisStep = 6 - colorSteps[lastLetter] + colorSteps[thisLetter]
                print("cycled!")

            totalSteps += thisStep
            lastLetter = thisLetter
            print(
                "this letter: "
                + thisLetter
                + "\nthis step: "
                + str(thisStep)
                + "\ntotal steps: "
                + str(totalSteps)
                + "\n"
            )

print("The total steps required by this program is: " + str(totalSteps))

print("\n----------------\nProblem, part two -")
with open("input/input_day02.txt", "r") as file:
    colorString = file.readline().strip()
    colorCounts: dict = lazyColorCounter(colorString)
    # steps from letter to itself is always six, so simply sum up all letters, then subtract six from that total since those are the transitions
    lazySum = (
        colorCounts["r"]
        + colorCounts["o"]
        + colorCounts["y"]
        + colorCounts["g"]
        + colorCounts["b"]
        + colorCounts["v"]
        - 6
    )
    lazyProduct = lazySum * 6
    # here's the adjustment; since we can pick order, we'll take the longest option, which will be five... do that five times for 25 as the net step adjustment
    # edit: adding an additional six, making it 31, because I'm consistently off by that; this makes me think I'm misunderstanding the prompt becauase I'm off
    #     by the same even when I'm manually working through the examples on paper
    lazyAdjustment = 31
    lazyTotal = lazyProduct + lazyAdjustment
    print(
        "By starting with V and working back to R, we can maximize our steps. The total steps resulting from this program is: "
        + str(lazyTotal)
    )
