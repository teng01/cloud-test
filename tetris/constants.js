const COLS = 10;
const ROWS = 20;

const COLORS = [
  null,
  '#ff3333', // 1 I - red
  '#ff9900', // 2 O - orange
  '#ffee00', // 3 T - yellow
  '#33cc33', // 4 S - green
  '#00ccff', // 5 Z - cyan
  '#3366ff', // 6 J - blue
  '#cc33ff', // 7 L - purple
];

const SHAPES = [
  null,
  [[1,1,1,1]],          // I
  [[2,2],[2,2]],         // O
  [[0,3,0],[3,3,3]],     // T
  [[0,4,4],[4,4,0]],     // S
  [[5,5,0],[0,5,5]],     // Z
  [[6,0,0],[6,6,6]],     // J
  [[0,0,7],[7,7,7]],     // L
];

// Points awarded per lines cleared (index = number of lines)
const POINTS = [0, 100, 300, 500, 800];
