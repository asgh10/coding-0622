#78P
#빅오 표기법(Big-O Notation)은 알고리즘의 실행 시간 증가 정도
#입력데이터가 많아 질수록 프로그램이 얼마나 느려지는지
#O(1):입력크기와 상관없이 항상 같은 시간
a = [10, 20, 30, 40, 50]
a[2]
#리스트에서 인덱스로 접근하는 것은 한 번에 찾기 때문에 빠릅니다

#O(n): 데이터의 개수 만큼 반복(학생수가 2배가 되면 반복도 2배)
a = [1, 2, 3, 4, 5]
for i in a:
    print(i)
    
#O(n^2) : 반복문 안에 반복문
for i in range(5):
    for j in range(5):
        print(i, j)

#O(log n): 반씩 줄여가며 탐색
#대표 예시: 이진 탐색 (Binary Search)
start = 1
end = 100
while start <= end:
    mid = (start + end) //2
    print(mid)
    break
#한 번 검사할 때마다 범위를 절반으로 줄입니다

#O(n log n) 효율적인 정렬 알고리즘에서 많이 사용
a = [5, 2, 4, 1, 3]
a.sort()
print(a)


x = ['순록','다람쥐','토끼','곰','거북이']
print(x.index('거북이'))


#p96
x = [['raccon', 10, 300], ['fox', 40, 600], ['reindeer', 20, 500],
['cat', 70, 800]]
print(x[0][1])#10
print(x[1][1])#40

print([y for y in x if y[0]=='reindeer'])