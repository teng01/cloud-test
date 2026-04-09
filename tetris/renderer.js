/**
 * Canvas rendering: board, active piece, ghost, next-piece preview.
 */
const Renderer = (() => {
  let boardCanvas, boardCtx, nextCanvas, nextCtx, cellSize;

  function init() {
    boardCanvas = document.getElementById('board-canvas');
    boardCtx    = boardCanvas.getContext('2d');
    nextCanvas  = document.getElementById('next-canvas');
    nextCtx     = nextCanvas.getContext('2d');
  }

  function resize() {
    const maxH = window.innerHeight - 200;
    const maxW = Math.min(window.innerWidth - 100, 220);
    cellSize = Math.floor(Math.min(maxH / ROWS, maxW / COLS));
    boardCanvas.width  = cellSize * COLS;
    boardCanvas.height = cellSize * ROWS;
  }

  function getCellSize() { return cellSize; }
  function getBoardCanvas() { return boardCanvas; }

  function drawCell(ctx, x, y, colorId, size) {
    if (!colorId) return;
    const color = COLORS[colorId];
    const px = x * size, py = y * size;
    const pad = Math.max(1, size * 0.06);

    ctx.fillStyle = color;
    ctx.fillRect(px + pad, py + pad, size - pad * 2, size - pad * 2);

    ctx.fillStyle = 'rgba(255,255,255,0.35)';
    ctx.fillRect(px + pad, py + pad, size - pad * 2, size * 0.28);

    ctx.fillStyle = 'rgba(0,0,0,0.3)';
    ctx.fillRect(px + pad, py + size * 0.72 - pad, size - pad * 2, size * 0.28);
  }

  function drawBoard(piece) {
    const grid = Board.get();
    boardCtx.clearRect(0, 0, boardCanvas.width, boardCanvas.height);

    // Grid lines
    boardCtx.strokeStyle = '#1a1a2e';
    boardCtx.lineWidth = 0.5;
    for (let r = 0; r <= ROWS; r++) {
      boardCtx.beginPath();
      boardCtx.moveTo(0, r * cellSize);
      boardCtx.lineTo(boardCanvas.width, r * cellSize);
      boardCtx.stroke();
    }
    for (let c = 0; c <= COLS; c++) {
      boardCtx.beginPath();
      boardCtx.moveTo(c * cellSize, 0);
      boardCtx.lineTo(c * cellSize, boardCanvas.height);
      boardCtx.stroke();
    }

    // Locked cells
    grid.forEach((row, r) =>
      row.forEach((val, c) => drawCell(boardCtx, c, r, val, cellSize))
    );

    if (!piece) return;

    // Ghost piece
    const gy = Piece.ghostY(piece);
    if (gy !== piece.y) {
      boardCtx.globalAlpha = 0.2;
      piece.shape.forEach((row, r) =>
        row.forEach((val, c) => {
          if (val) drawCell(boardCtx, piece.x + c, gy + r, val, cellSize);
        })
      );
      boardCtx.globalAlpha = 1;
    }

    // Active piece
    piece.shape.forEach((row, r) =>
      row.forEach((val, c) => {
        if (val) drawCell(boardCtx, piece.x + c, piece.y + r, val, cellSize);
      })
    );
  }

  function drawNext(nextPiece) {
    const s = 15;
    nextCtx.clearRect(0, 0, nextCanvas.width, nextCanvas.height);
    const shape = nextPiece.shape;
    const ox = Math.floor((4 - shape[0].length) / 2);
    const oy = Math.floor((4 - shape.length) / 2);
    shape.forEach((row, r) =>
      row.forEach((val, c) => {
        if (val) drawCell(nextCtx, ox + c, oy + r, val, s);
      })
    );
  }

  return { init, resize, getCellSize, getBoardCanvas, drawBoard, drawNext };
})();
