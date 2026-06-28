def count_paths(maze, r=0, c=0):
    n = len(maze)   
    # 1. Out of bounds or hit a wall (0)
    if r >= n or c >= n or maze[r][c] == 0:
        return 0        
    # 2. Reached the bottom-right corner
    if r == n - 1 and c == n - 1:
        return 1        
    # 3. Sum paths from moving Down and moving Right
    return count_paths(maze, r + 1, c) + count_paths(maze, r, c + 1)

# Example 3x3 Maze (1 = path, 0 = wall)
grid = [
    [1, 1, 1],
    [1, 0, 1],
    [1, 1, 1]
]

print("Total ways to escape:", count_paths(grid))
