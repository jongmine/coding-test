"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next
"""

from collections import deque


class Solution:
    def connect(self, root: 'Optional[Node]') -> 'Optional[Node]':

        # 같은 레벨의 우측 노드를 next로 연결, 없으면 NULL
        # 같은 레벨을 큐에 넣고 큐가 비어있으면 해당 노드의 next를 NULL로

        # 빈 트리인 경우
        if root is None:
            return None

        queue = deque([root])

        while queue:
            # 레벨에 존재하는 모든 노드의 개수
            same_level_nodes = len(queue)

            for i in range(same_level_nodes):
                cur_node = queue.popleft()

                # 맨 오른쪽 노드가 아니라면 오른쪽 노드와 연결
                if i < same_level_nodes - 1: 
                    cur_node.next = queue[0]

                if cur_node.left: # 리프노드의 경우 실행되지 않도록 유효성 검사
                    queue.append(cur_node.left)

                if cur_node.right: # 리프노드의 경우 실행되지 않도록 유효성 검사
                    queue.append(cur_node.right)
        
        return root
