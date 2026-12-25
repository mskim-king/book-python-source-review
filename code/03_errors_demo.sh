# 이 장에서 자주 만나는 오류를 일부러 만들어 봅니다.
echo "--- ① =와 ==를 헷갈림"
python3 -I -c 'score = 72
if score = 72:
    print("같다")'
echo "--- ② 들여쓰기를 빠뜨림"
python3 -I -c 'for i in range(2):
print(i)'
echo "--- ③ 끝나지 않는 반복을 1초 뒤 Control-C(중단 신호)로 멈춤"
timeout -s INT 1 python3 -I -c 'while True:
    pass'
