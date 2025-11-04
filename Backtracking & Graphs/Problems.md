# Problems

## Problem 1: Subsets

Given an array nums of unique integers, return all possible subsets of nums. The solution set must not contain duplicate subsets. You may return the solution in any order.

### Example 1
```python
Input: nums = [1,2,3]
Output: [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]
```

### Example 2
```python
Input: nums = [7]
Output: [[],[7]]
```

### Logic

Think of building subsets as walking through the array one index at a time and, for every number, asking a **yes/no** question:

> “Do I want to take this number in my current subset or skip it?”

That’s it. Each number gives 2 choices → overall we get (2^n) subsets.

Here’s the same idea, structured:

1. **State we care about**:

   * current index `i` in `nums`
   * current subset `path` we are building
   * final result list `res`

2. **Base case**:

   * If `i == len(nums)`, it means we have considered every element.
   * Whatever `path` we have built till now is a valid subset → append it to `res` and return.

3. **Recursive choices at index `i`**:

   * **Choice 1: Exclude** `nums[i]`

     * Move to the next index without adding the current element.
   * **Choice 2: Include** `nums[i]`

     * Add `nums[i]` to the current path, then move to the next index.

4. **Why this works**:

   * Every element is either picked or not picked.
   * We explore **all** such combinations by recursion.
   * Since the input has **unique** integers, we don’t have to worry about duplicate subsets.

5. **Tiny walkthrough (nums = [7])**:

   * Start: `i = 0`, path = []
   * Exclude 7 → reach end → subset = []
   * Include 7 → reach end → subset = [7]
   * Result = `[[], [7]]`

You can remember it like this:

> “At each index: try without it, then try with it. Stop when you run out of elements.”

### Code

```python
class Solution:

    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        def dfs(path, index):
            if index >= len(nums):
                result.append(path[:])
                return

            # Include the element
            path.append(nums[index])
            dfs(path, index + 1)
            path.pop()

            # Continue by skipping the element
            dfs(path, index + 1)
        
        dfs([], 0)
        return result
```

## Problem 2: Combination Sum

You are given an array of distinct integers nums and a target integer target. Your task is to return a list of all unique combinations of nums where the chosen numbers sum to target.

The same number may be chosen from nums an unlimited number of times. Two combinations are the same if the frequency of each of the chosen numbers is the same, otherwise they are different.

You may return the combinations in any order and the order of the numbers in each combination can be in any order.

### Example 1
```python
Input: 
nums = [2,5,6,9] 
target = 9

Output: [[2,2,5],[9]]
```

### Example 2
```python
Input: 
nums = [3,4,5]
target = 16

Output: [[3,3,3,3,4],[3,3,5,5],[4,4,4,4],[3,4,4,5]]
```

### Logic
This problem is just controlled backtracking: for each number, we decide **“keep using it again”** or **“move on to the next number.”** Because we’re allowed to reuse numbers, we don’t advance the index when we pick it.

Here’s the structure to remember:

1. **State we track**:

   * `i`: current index in `nums`
   * `path`: current combination we’re building
   * `curr_sum`: sum of numbers in `path`
   * `res`: final list of valid combinations

2. **Base cases**:

   * If `curr_sum == target`:

     * we found a valid combination → add a **copy** of `path` to `res` and return.
   * If `curr_sum > target` **or** `i == len(nums)`:

     * this path can’t lead to a solution → stop (prune).

3. **Choices at index `i`**:
   We have **two** choices for `nums[i]`:

   * **Choice 1: Include `nums[i]`**

     * Append `nums[i]` to `path`
     * Increase `curr_sum` by `nums[i]`
     * **Stay on the same index `i`** (because we can use the same number unlimited times)
     * Recurse

   * **Choice 2: Skip `nums[i]`**

     * Don’t add it
     * Move to next index → recurse with `i + 1`

4. **Why this avoids duplicates**:

   * We always move **forward** in the array when we skip a number.
   * We never go back to earlier numbers, so the same combination won’t be formed in a different order.

5. **Mental template**:

   > “Try to take it (and stay), or skip it (and go ahead). Stop if sum hits target or goes beyond.”

That’s it. This pattern = "unlimited picks → stay on same index when picking."

### Code

```python
class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []

        def dfs(path, index):

            if index >= len(nums):
                return

            total = sum(path)
            if total > target:
                return

            if total == target:
                result.append(path[:])
                return

            # Repeat the number
            path.append(nums[index])
            dfs(path, index)
            path.pop()

            # Try other number
            dfs(path, index + 1)

        dfs([], 0)
        return result
```

## Problem 3: Combination Sum II

You are given an array of integers candidates, which may contain duplicates, and a target integer target. Your task is to return a list of all unique combinations of candidates where the chosen numbers sum to target.

Each element from candidates may be chosen at most once within a combination. The solution set must not contain duplicate combinations.

You may return the combinations in any order and the order of the numbers in each combination can be in any order.

### Example 1
```python
Input: candidates = [9,2,2,4,6,1,5], target = 8

Output: [
  [1,2,5],
  [2,2,4],
  [2,6]
]
```

### Example 2
```python
Input: candidates = [1,2,3,4,5], target = 7

Output: [
  [1,2,4],
  [2,5],
  [3,4]
]
```

### Logic


### Code
```python
class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []
        visited = set()
        candidates.sort()

        def dfs(path, index, total):

            if total == target and tuple(path) not in visited:
                visited.add(tuple(path))
                result.append(path[:])

            if index >= len(candidates):
                return

            if total > target:
                return

            # Either include the number or exclude it
            path.append(candidates[index])
            dfs(path, index + 1, total + candidates[index])
            path.pop()

            dfs(path, index + 1, total)

        dfs([], 0, 0)
        return result
```

## Problem 4: Permutations

Given an array nums of unique integers, return all the possible permutations. You may return the answer in any order.

### Example 1
```python
Input: nums = [1,2,3]

Output: [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]
```

### Example 2
```python
Input: nums = [7]

Output: [[7]]
```

### Logic

### Code

```python
class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []

        def dfs(path):
            if len(path) == len(nums):
                result.append(path[:])
                return

            # At every decision point, we need to include all candidates except the one's already present
            for n in nums:
                if not n in path:
                    path.append(n)
                    dfs(path)
                    path.pop()

        dfs([])
        return result

```

## Problem 5: Generate Parentheses
You are given an integer n. Return all well-formed parentheses strings that you can generate with n pairs of parentheses.

### Example 1
```python
Input: n = 1

Output: ["()"]
```

### Example 2
```python
Input: n = 3

Output: ["((()))","(()())","(())()","()(())","()()()"]
```

### Logic

### Code
```python
class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        candidates = ['(', ')']
        result = []

        def dfs(path, available):

            # No more parenthesis are available
            if not(available['('] + available[')']):
                result.append(path[:])
                return

            # Since there are unique candidates and results are equi-length, we should use a for loop
            for ele in candidates:

                # Open parenthesis can be added to the path if number of open parenthesis used currently is greated than or equal to 
                # number of closed parenthesis and there are available open parenthesis left.
                if ele == '(' and available['('] <= available[')'] and available['(']:
                    new_path = path + ele
                    available[ele] -= 1
                    dfs(new_path, available)
                    available[ele] += 1

                # Closed parenthesis can be added to path if number of open parenthesis used is greated than closed parenthesis used and
                # there are closed parenthesis available to use
                if ele == ')' and available['('] < available[')'] and available[')']:
                    new_path = path + ele
                    available[ele] -= 1
                    dfs(new_path, available)
                    available[ele] += 1

        dfs('', { '(': n, ')': n})
        return result
```

## Problem 6: Word Search
Given a 2-D grid of characters board and a string word, return true if the word is present in the grid, otherwise return false.

For the word to be present it must be possible to form it with a path in the board with horizontally or vertically neighboring cells. The same cell may not be used more than once in a word.

### Example 1
```python
Input: 
board = [
  ["A","B","C","D"],
  ["S","A","A","T"],
  ["A","C","A","E"]
],
word = "CAT"

Output: true
```

### Example 2:
```python
Input: 
board = [
  ["A","B","C","D"],
  ["S","A","A","T"],
  ["A","C","A","E"]
],
word = "BAT"

Output: false
```


### Logic


### Code
```python
class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        def dfs(path, index):
            if index >= len(word):
                return True

            for i in range(len(board)):
                for j in range(len(board[0])):
                    if board[i][j] == word[index]:

                        # Check if (i,j) is already visited
                        if [i,j] in path:
                            continue

                        # Ensure that (i,j) is a neighbouring cell of the previous find
                        if path:
                            neighbour = [[path[-1][0]+e[0], path[-1][1]+e[1]] for e in [[1,0], [-1, 0], [0, 1], [0, -1]]]
                            if [i,j] not in neighbour:
                                continue

                        path.append([i,j])
                        ret = dfs(path, index + 1)
                        path.pop()
                        if not ret:
                            continue
                        return True
            return False
        return dfs([], 0)
```

## Problem 7: Letter Combinations of a Phone Number
You are given a string digits made up of digits from 2 through 9 inclusive.

Each digit (not including 1) is mapped to a set of characters as shown below:

A digit could represent any one of the characters it maps to.

Return all possible letter combinations that digits could represent. You may return the answer in any order.


### Example 1
```python
Input: digits = "34"

Output: ["dg","dh","di","eg","eh","ei","fg","fh","fi"]
```

### Example 2
```python
Input: digits = ""

Output: []
```

### Logic

### Code
```python
class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        result = []
        digi_map = {
            "2": ['a', 'b', 'c'],
            "3": ['d', 'e', 'f'],
            "4": ['g', 'h', 'i'],
            "5": ['j', 'k', 'l'],
            "6": ['m', 'n', 'o'],
            "7": ['p', 'q', 'r', 's'],
            "8": ['t', 'u', 'v'],
            "9": ['w', 'x', 'y', 'z']
        }

        def dfs(path, index):
            if index >= len(digits):
                if path:
                    result.append(path)
                return

            for ele in digi_map[digits[index]]:
                dfs(path + ele, index + 1)

        dfs("", 0)
        return result   
```

## Problem 8: N-Queens
The n-queens puzzle is the problem of placing n queens on an n x n chessboard so that no two queens can attack each other.

A queen in a chessboard can attack horizontally, vertically, and diagonally.

Given an integer n, return all distinct solutions to the n-queens puzzle.

Each solution contains a unique board layout where the queen pieces are placed. 'Q' indicates a queen and '.' indicates an empty space.

You may return the answer in any order.

### Example 1
```python
Input: n = 4

Output: [[".Q..","...Q","Q...","..Q."],["..Q.","Q...","...Q",".Q.."]]
```

### Logic

### Code
```python
class Solution:
    def isValid(self, board, r, c):

        n = len(board)

        # Check if queen present vertically
        for j in range(len(board[0])):
            if board[r][j] == "Q":
                return False

        # Check if queen present horizontally
        for i in range(len(board)):
            if board[i][c] == "Q":
                return False

        # Check if queen present in left forward diagnals
        i = r + 1
        j = c + 1
        while i < n and j < n:
            if board[i][j] == "Q":
                return False
            i += 1
            j += 1

        # Check if queen present in right forward diagnals
        i = r - 1
        j = c - 1
        while i >= 0 and j >= 0:
            if board[i][j] == "Q":
                return False
            i -= 1
            j -= 1

        # Check if queen present in right backward diagnals
        i = r + 1
        j = c - 1
        while i < n and j >= 0:
            if board[i][j] == "Q":
                return False
            i += 1
            j -= 1

        # Check if queen present in left backward diagnals
        i = r - 1
        j = c + 1
        while i >= 0 and j < n:
            if board[i][j] == "Q":
                return False
            i -= 1
            j += 1

        return True


    def solveNQueens(self, n: int) -> List[List[str]]:
        result = []
        board = [["."]*n for _ in range(n)]

        def dfs(r: int, placed: int):
            if placed == n:
                result.append(["".join(e) for e in board])

            if r < 0 or r >= n:
                return

            # At every row, we need to place the queen at some col
            for c in range(n):

                # Place queen if it is a valid placement
                if self.isValid(board, r , c):
                    board[r][c] = "Q"
                    dfs(r + 1, placed + 1)
                    board[r][c] = "."

        dfs(0, 0)
        return result
```

## Problem 9: Number of Islands
Given a 2D grid grid where '1' represents land and '0' represents water, count and return the number of islands.

An island is formed by connecting adjacent lands horizontally or vertically and is surrounded by water. You may assume water is surrounding the grid (i.e., all the edges are water).

### Example 1
```python
Input: grid = [
    ["0","1","1","1","0"],
    ["0","1","0","1","0"],
    ["1","1","0","0","0"],
    ["0","0","0","0","0"]
  ]
Output: 1
```

### Logic

### Code
```python
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        n = 0
        visited = set()
        ROW = len(grid)
        COL = len(grid[0])
        
        def dfs(r, c):
            if r < 0 or r >= ROW or c < 0 or c >= COL or grid[r][c] == "0" or (r,c) in visited:
                return

            
            visited.add((r,c))
            
            dfs(r, c + 1)
            dfs(r, c - 1)
            dfs(r + 1, c)
            dfs(r - 1, c)


        for i in range(ROW):
            for j in range(COL):
                if grid[i][j] == "1" and (i,j) not in visited:
                    n += 1
                    dfs(i, j)

        return n
```

## Problem 10: Course Schedule II
You are given an array prerequisites where prerequisites[i] = [a, b] indicates that you must take course b first if you want to take course a.

For example, the pair [0, 1], indicates that to take course 0 you have to first take course 1.
There are a total of numCourses courses you are required to take, labeled from 0 to numCourses - 1.

Return a valid ordering of courses you can take to finish all courses. If there are many valid answers, return any of them. If it's not possible to finish all courses, return an empty array.

### Example 1
```python
Input: numCourses = 3, prerequisites = [[1,0]]

Output: [0,1,2]
```

### Logic

### Code
```python
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        dep_map = { i: [] for i in range(numCourses) }

        for e in prerequisites:
            dep_map[e[0]].append(e[1])

        result = []
        visited = set()

        def dfs(course, path):
            if course in path:
                return False

            path.add(course)

            for dep in dep_map[course]:
                if not dfs(dep, path.copy()):
                    return False

            if course not in visited:
                visited.add(course)
                result.append(course)

            return True

        for course in range(numCourses):
            if not course in visited:
                if not dfs(course, set()):
                    return []
                    
        return result
```