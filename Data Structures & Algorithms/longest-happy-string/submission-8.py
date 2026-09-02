import heapq

class Solution:
    '''
    problem description:
    - return the longest possible string that has the following constraints:    
        - must only contain 'a', 'b' and 'c'
        - does not have the substring 'xxx' where x = a, b, or c
        - there at most x occurences of 'x' where x = a, b, or c

    solution:
    - using a heap as my data structure because we need the largest available number at each iter
    - heapify a list of tuples where (int, char) -> not including char where their int == 0
    - we will negate all the ints, to create a max heap
    - we will have a loop until the heap is empty
        - pop and take the abs value of the int
        - if char != prev_char 
            - we will add 2 of the corresponding chars and then decrement 2 from the int
        - else
            - we will pop another and add one of that string and 2 of the previous string and update
            - push them back
        - if int is zero, we will not push them back 
    - return the appending string
    '''

    def update_tuple(self, max_tuple):
        result = ""
        new_int = 0

        if abs(max_tuple[0]) >= 2:
            new_int = max_tuple[0] + 2
            result = max_tuple[1] + max_tuple[1]

        else:
            result = max_tuple[1]

        return (result, new_int)

    def longestDiverseString(self, a, b, c):
        result = ""
        prev_char = "" 
        tuples = []

        if a != 0:
            tuples.append((-a, 'a'))
        if b != 0:
            tuples.append((-b, 'b'))
        if c != 0:
            tuples.append((-c, 'c'))

        heapq.heapify(tuples)

        while tuples:
            max_tuple = heapq.heappop(tuples)
            
            if prev_char != max_tuple[1]:
                updates = self.update_tuple(max_tuple)
                result += updates[0]
                new_int = updates[1]

                if new_int != 0:
                    heapq.heappush(tuples, (new_int, max_tuple[1]))
            else:
                if tuples:
                    second_tuple = heapq.heappop(tuples)
                    result += second_tuple[1]
                    second_int = second_tuple[0] + 1

                    if second_int != 0:
                        prev_char = result[-1]
                        heapq.heappush(tuples, (second_int, second_tuple[1]))

                    heapq.heappush(tuples, max_tuple)

            prev_char = result[-1]
        return result
