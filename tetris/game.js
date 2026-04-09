/**
 * Main game loop: state management, scoring, overlay, and entry point.
 */
const Game = (() => {
  let piece, nextPiece;
  let score, level, lines;
  let dropInterval, lastTime, animId;
  let running = false;

  // ── Public actions (called by Controls) ───────────────────────────────────

  function isRunning() { return running; }

  function moveLeft() {
    if (Board.isValid(piece.shape, piece.x - 1, piece.y)) piece.x--;
    Renderer.drawBoard(piece);
  }

  function moveRight() {
    if (Board.isValid(piece.shape, piece.x + 1, piece.y)) piece.x++;
    Renderer.drawBoard(piece);
  }

  function moveDown() {
    if (Board.isValid(piece.shape, piece.x, piece.y + 1)) {
      piece.y++;
    } else {
      _lock();
    }
    Renderer.drawBoard(piece);
  }

  function rotate() {
    const rotated = Piece.tryRotate(piece);
    if (rotated) piece = rotated;
    Renderer.drawBoard(piece);
  }

  function hardDrop() {
    while (Board.isValid(piece.shape, piece.x, piece.y + 1)) piece.y++;
    _lock();
    Renderer.drawBoard(piece);
  }

  // ── Internal ───────────────────────────────────────────────────────────────

  function _lock() {
    const cleared = Board.lock(piece);
    if (cleared > 0) {
      lines += cleared;
      score += POINTS[cleared] * level;
      level = Math.floor(lines / 10) + 1;
      dropInterval = Math.max(100, 800 - (level - 1) * 70);
      _updateUI();
    }
    piece = nextPiece;
    nextPiece = Piece.random();
    Renderer.drawNext(nextPiece);

    if (!Board.isValid(piece.shape, piece.x, piece.y)) {
      _gameOver();
    }
  }

  function _updateUI() {
    document.getElementById('score-display').textContent = score;
    document.getElementById('level-display').textContent = level;
    document.getElementById('lines-display').textContent = lines;
  }

  function _loop(now) {
    if (!running) return;
    if (now - lastTime >= dropInterval) {
      lastTime = now;
      if (Board.isValid(piece.shape, piece.x, piece.y + 1)) {
        piece.y++;
      } else {
        _lock();
      }
    }
    Renderer.drawBoard(piece);
    animId = requestAnimationFrame(_loop);
  }

  function _start() {
    Board.create();
    score = 0; level = 1; lines = 0;
    dropInterval = 800;
    _updateUI();

    piece     = Piece.random();
    nextPiece = Piece.random();
    Renderer.drawNext(nextPiece);

    running  = true;
    lastTime = performance.now();
    _hideOverlay();
    animId = requestAnimationFrame(_loop);
  }

  function _gameOver() {
    running = false;
    cancelAnimationFrame(animId);
    _showOverlay('游戏结束', '得分：' + score, '再来一局');
  }

  function _showOverlay(title, scoreText, btnLabel) {
    document.getElementById('overlay-title').textContent = title;
    document.getElementById('final-score').textContent  = scoreText;
    document.getElementById('start-btn').textContent    = btnLabel;
    document.getElementById('overlay').style.display    = 'flex';
  }

  function _hideOverlay() {
    document.getElementById('overlay').style.display = 'none';
  }

  // ── Bootstrap ──────────────────────────────────────────────────────────────

  function init() {
    Renderer.init();
    Renderer.resize();
    Controls.init();

    window.addEventListener('resize', () => {
      Renderer.resize();
      if (running) Renderer.drawBoard(piece);
    });

    document.getElementById('start-btn').addEventListener('click', _start);
  }

  return { init, isRunning, moveLeft, moveRight, moveDown, rotate, hardDrop };
})();

// Entry point
document.addEventListener('DOMContentLoaded', () => Game.init());
