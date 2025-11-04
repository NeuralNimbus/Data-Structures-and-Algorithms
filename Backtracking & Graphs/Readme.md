# Backtracking

## Template
Backtracking usually has the following template:

```python
def solution(params...):
    result = []
    def dfs(path, params...):

        # Success base case
        if base_case_condition:

            # Ensure to add deep copy of the solution 
            result.append(path[:])
            return

        for choice in candidates:
            if violates_constraints:
                continue
            
            # Make choice
            path.append(choice)

            # Backtrack with the choice
            dfs(path, updated_params)

            # Undo choice
            path.pop()

            # The same above backtracking logic can be continued based upon recurssion logic per candidate element ...

    dfs(initial_path, initial_params...)
    return result
```

## Mindmap

1. **One solution or all Possible solutions:** If all solutions are required then define the `dfs()` function local to the solution function with a `result` variable defined outside the `dfs()` function to store all the possible solutions. Return only `None` in the base cases of the `dfs()` function. If only one solution is required, either define the `dfs()` outside the solution function and return the valid solution or try to use the solution function itself recursively.

2. **Candidates contain duplicate or not:** If the candidates contain duplicate elements, then `sort()` the candidates before calling the `dfs()` function. 

3. **Use candidate elements once or multiple times:** If every candidate element is supposed to be used only once (irrespective whether the candidates contain duplicate or not), then for each `i`th candidate recurse for `(i+1)`th candidate. If candidate elements can be repeated then for every `i`th candidate recurse for `(i+1)`th candidate as well as the `i`th candidate itself (but use the same updated param to mark that the candidatew is procesed but we have chose to exclude it). Include a variable in the `dfs()` function that limits the number of repeatation of a given element.

4. **Controlling duplicates:**
    1. If there are duplicates within a solution, sorting the candidates can help
    2. If there are duplicate solutions in the result set, create a unique check beforing adding the solution to the result set.  Uniqueness can be checked using a dictionary, `visited = {}` variable outside `dfs()` in the same level as `result=[]`.

5. **Are solutions all equi-length or variable:** If all solutions are equi-length, use a `for`-loop within the `dfs()` function to parse through all candidate elements at every recursion step. If solutions can be of variable length, then `for`-loop may not be required.