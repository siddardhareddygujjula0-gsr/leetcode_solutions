from collections import deque
class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        q = deque(students)
        i = 0
        fail = 0
        while q and fail < len(q):
            if q[0] == sandwiches[i]:
                q.popleft()
                i+=1
                fail = 0
            else:
                q.append(q.popleft())
                fail += 1
        return len(q)

    