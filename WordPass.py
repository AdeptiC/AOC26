seed = "nrjgmfpv"
start = 1492 - 1 # 0-index
length = 16

word = seed

def getNewWord(word, N):
    if N == 0:
        return word + word[N::-1]
    return word + word[N*2:N-1:-1]

n = 0
while len(word) < start + length - 1:
    word = getNewWord(word, n)
    n += 1

print(word[start:start+length])