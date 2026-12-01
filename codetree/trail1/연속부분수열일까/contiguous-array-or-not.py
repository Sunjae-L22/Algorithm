N1, N2 = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))

window = N1 - N2 + 1
answer = "No"

for i in range(window):
    for j in range(N2):
        if A[i+j] != B[j]:
            break
    
    else:
        answer = "Yes"
        break

print(answer)