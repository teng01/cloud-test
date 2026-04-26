/**
 * Keyboard, touch-swipe, and on-screen button input handling.
 * Calls into Game for all actions.
 */
const Controls = (() => {
  function init() {
    _initButtons();
    _initTouch();
    _initKeyboard();
  }

  // ── On-screen buttons ──────────────────────────────────────────────────────

  function _addTap(id, fn) {
    const el = document.getElementById(id);
    let interval;
    const isRepeat = ['btn-left', 'btn-right', 'btn-down'].includes(id);

    const onStart = (e) => {
      e.preventDefault();
      fn();
      if (isRepeat) interval = setInterval(fn, 120);
    };
    const onEnd = () => clearInterval(interval);

    el.addEventListener('touchstart', onStart, { passive: false });
    el.addEventListener('touchend', onEnd);
    el.addEventListener('mousedown', onStart);
    el.addEventListener('mouseup', onEnd);
  }

  function _initButtons() {
    _addTap('btn-rotate', () => Game.rotate());
    _addTap('btn-left',   () => Game.moveLeft());
    _addTap('btn-right',  () => Game.moveRight());
    _addTap('btn-down',   () => Game.moveDown());
    _addTap('btn-drop',   () => Game.hardDrop());
  }

  // ── Touch swipe on board canvas ────────────────────────────────────────────

  let touchStartX, touchStartY, touchStartTime;

  function _initTouch() {
    const canvas = Renderer.getBoardCanvas();

    canvas.addEventListener('touchstart', (e) => {
      const t = e.touches[0];
      touchStartX = t.clientX;
      touchStartY = t.clientY;
      touchStartTime = Date.now();
    }, { passive: true });

    canvas.addEventListener('touchend', (e) => {
      if (!Game.isRunning()) return;
      const t = e.changedTouches[0];
      const dx = t.clientX - touchStartX;
      const dy = t.clientY - touchStartY;
      const dt = Date.now() - touchStartTime;
      const absDx = Math.abs(dx), absDy = Math.abs(dy);

      if (dt < 250 && absDx < 20 && absDy < 20) {
        Game.rotate();
      } else if (absDx > absDy) {
        if (dx > 30)  Game.moveRight();
        else if (dx < -30) Game.moveLeft();
      } else {
        if (dy > 80)  Game.hardDrop();
        else if (dy > 30) Game.moveDown();
      }
    }, { passive: true });
  }

  // ── Keyboard ───────────────────────────────────────────────────────────────

  function _initKeyboard() {
    document.addEventListener('keydown', (e) => {
      if (!Game.isRunning()) return;
      switch (e.key) {
        case 'ArrowLeft':  e.preventDefault(); Game.moveLeft();   break;
        case 'ArrowRight': e.preventDefault(); Game.moveRight();  break;
        case 'ArrowDown':  e.preventDefault(); Game.moveDown();   break;
        case 'ArrowUp':    e.preventDefault(); Game.rotate();     break;
        case ' ':          e.preventDefault(); Game.hardDrop();   break;
      }
    });
  }

  return { init };
})();
