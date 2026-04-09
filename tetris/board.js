/**
 * Board state and line-clearing logic.
 */
const Board = (() => {
  let grid;

  function create() {
    grid = Array.from({ length: ROWS }, () => new Array(COLS).fill(0));
  }

  function get() {
    return grid;
  }

  /** Returns true if the given shape fits at (ox, oy). */
  function isValid(shape, ox, oy) {
    for (let r = 0; r < shape.length; r++) {
      for (let c = 0; c < shape[r].length; c++) {
        if (!shape[r][c]) continue;
        const x = ox + c, y = oy + r;
        if (x < 0 || x >= COLS || y >= ROWS) return false;
        if (y >= 0 && grid[y][x]) return false;
      }
    }
    return true;
  }

  /** Locks a piece into the board and returns the number of lines cleared. */
  function lock(piece) {
    piece.shape.forEach((row, r) =>
      row.forEach((val, c) => {
        if (val && piece.y + r >= 0)
          grid[piece.y + r][piece.x + c] = val;
      })
    );
    return clearLines();
  }

  function clearLines() {
    let cleared = 0;
    for (let r = ROWS - 1; r >= 0; r--) {
      if (grid[r].every(cell => cell !== 0)) {
        grid.splice(r, 1);
        grid.unshift(new Array(COLS).fill(0));
        cleared++;
        r++;
      }
    }
    return cleared;
  }

  return { create, get, isValid, lock };
})();
