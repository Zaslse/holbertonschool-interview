# Island Perimeter

`island_perimeter(grid)` counts four edges per land cell and subtracts two
for each shared edge with the cell above or to the left. This counts each
shared edge once. The scan uses O(rows × columns) time and O(1) extra space.

Example: `island_perimeter([[1, 0], [1, 1]])` returns `8`.
