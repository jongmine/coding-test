# uid로 사용자 식별, 닉네임 중복 가능
# key: uid, val: 닉네임 


def solution(record):
    
    users = {} # key: uid, val: nickname
    
    # Leave만 제외하고 닉네임 최신화
    for r in record:
        parts = r.split() # 입/퇴장/닉변, uid, 닉네임
        if parts[0] != 'Leave':
            users[parts[1]] = parts[2]
        
    # 조회
    answer = []
    for r in record:
        parts = r.split() # 입/퇴장/닉변, uid, 닉네임
        if parts[0] == 'Enter':
            msg = users[parts[1]] + '님이 들어왔습니다.'
            answer.append(msg)
        elif parts[0] == 'Leave':
            msg = users[parts[1]] + '님이 나갔습니다.'
            answer.append(msg)
            
    return answer
