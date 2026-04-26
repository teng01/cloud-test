/**
 * Piece creation and rotation logic.
 */
const Piece = (() => {
  function random() {
    const id = Math.floor(Math.random() * 7) + 1;
    const shape = SHAPES[id].map(row => [...row]);
    return {
      id,
      shape,
      x: Math.floor(COLS / 2) - Math.floor(shape[0].length / 2),
      y: 0,
    };
  }

  /** Returns a new shape rotated 90° clockwise. */
  function rotate(shape) {
    const rows = shape.length, cols = shape[0].length;
    const result = Array.from({ length: cols }, () => new Array(rows).fill(0));
    for (let r = 0; r < rows; r++)
      for (let c = 0; c < cols; c++)
        result[c][rows - 1 - r] = shape[r][c];
    return result;
  }

  /** Attempts to rotate piece in place (with wall-kick). Returns updated piece or null. */
  function tryRotate(piece) {
    const rotated = rotate(piece.shape);
    for (const kick of [0, -1, 1]) {
      if (Board.isValid(rotated, piece.x + kick, piece.y)) {
        return { ...piece, shape: rotated, x: piece.x + kick };
      }
    }
    return null;
  }

  /** Calculates ghost piece Y (where it would land). */
  function ghostY(piece) {
    let y = piece.y;
    while (Board.isValid(piece.shape, piece.x, y + 1)) y++;
    return y;
  }

  return { random, rotate, tryRotate, ghostY };
})();
