seed = "nrjgmfpv"
start = 1492 - 1 + 100_000_000_000_000    # 0-index
end = 1492 - 1 + 100_000_000_000_000 + 16 # 0-index

# seed = "abcde"
# start = 60 - 1 + 100_000_000_000_000
# end = 60 - 1 + 100_000_000_000_000 + 8

word = seed

def getNewWord(word, N):
    if N == 0:
        return word + word[N::-1]
    return word + word[N*2:N-1:-1]

n = 0
while len(word) < 1000:
    word = getNewWord(word, n)
    n += 1

while end > len(word) and start > len(word):
    curLength = len(seed)
    step = 0
    while curLength < start:
        step += 1
        curLength += step

    tempStart = start - curLength + step
    tempEnd = end - curLength + step

    if tempStart <= 0 or tempEnd <= 0:
        break

    start = step + (step - tempStart)
    end = step + (step - tempEnd)

if end < start:
    print(word[end-1:start-1][::-1])
else:
    print(word[start-1:end-1])