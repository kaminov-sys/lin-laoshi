// Custom sidebar icons, drawn for this app on a 24px grid.
// Line work uses currentColor; `.a` (fill) and `.as` (stroke) are the vermilion accent.
const svg = body => `<svg viewBox="0 0 24 24" width="21" height="21" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${body}</svg>`;

export const ICONS = {
  // Pavilion with upturned eaves
  dashboard: svg('<path d="M2.8 10.8c2.8-.4 6.4-2.6 9.2-6.3 2.8 3.7 6.4 5.9 9.2 6.3"/><path d="M6.3 11.2V20M17.7 11.2V20M4.3 20h15.4"/><path class="a" d="M10 20v-3.6a2 2 0 0 1 4 0V20z"/>'),
  // Sun rising over waves
  daily: svg('<circle class="a" cx="12" cy="8.6" r="4"/><path d="M2.8 15.8c1.5-1.4 3.1-1.4 4.6 0s3.1 1.4 4.6 0 3.1-1.4 4.6 0 3.1 1.4 4.6 0"/><path d="M6.2 20c1.3-1.1 2.6-1.1 3.9 0s2.5 1.1 3.8 0 2.6-1.1 3.9 0"/>'),
  // Bamboo slips tied with cord
  vocab: svg('<rect x="4.2" y="4" width="3.9" height="16" rx="1.2"/><rect x="10.05" y="4" width="3.9" height="16" rx="1.2"/><rect x="15.9" y="4" width="3.9" height="16" rx="1.2"/><path class="as" d="M2.6 8.6h18.8M2.6 15.4h18.8"/>'),
  // Speech bubble with a line of text
  phrases: svg('<path d="M4 6.6A2.6 2.6 0 0 1 6.6 4h10.8A2.6 2.6 0 0 1 20 6.6v6.8a2.6 2.6 0 0 1-2.6 2.6H11l-4.4 4v-4A2.6 2.6 0 0 1 4 13.4z"/><path d="M8 8.4h8"/><path class="as" d="M8 11.8h4.6"/>'),
  // Tangram square
  grammar: svg('<rect x="4" y="4" width="16" height="16" rx="1.2"/><path d="M4 4l16 16M20 4l-8 8M4 20l8-8M12 20l4-4"/><path class="a" d="M20 4.6v7.2L16.4 8.2z"/>'),
  // Calligraphy brush
  writing: svg('<path d="M20.2 3.8l-6.6 6.6"/><path d="M15.4 6.6l2 2"/><path class="a" d="M12.7 10.9c1.5 1.5 1.3 3.5-.2 5-1.8 1.8-4.8 2.8-7.7 3.3.5-2.9 1.5-5.9 3.3-7.7 1.5-1.5 3.1-2.1 4.6-.6z"/>'),
  // Teacup with steam: where conversations happen
  conversation: svg('<path d="M4.8 11.2h14.4c0 4.4-3 7.4-7.2 7.4s-7.2-3-7.2-7.4z"/><path d="M8 21h8"/><path class="as" d="M9.6 8c-1.1-1.3 1.1-2.4 0-4M14.4 8c-1.1-1.3 1.1-2.4 0-4"/>'),
  // The four Mandarin tone marks
  pronunciation: svg('<path d="M4 6.8h6"/><path d="M14.2 9.2L20 4.6"/><path class="as" d="M4 14.4l3 5 3-5"/><path d="M14.2 14.8l5.8 4.6"/>'),
  // Ear catching sound
  listening: svg('<path d="M7.6 10a5.6 5.6 0 0 1 11.2 0c0 3-2.6 3.8-3.6 5.6-.8 1.5-1 4.4-3.9 4.4-1.6 0-2.8-1-3.1-2.4"/><path d="M10.6 10a2.6 2.6 0 0 1 5.2 0c0 1.3-1.2 1.7-1.9 2.5"/><path class="as" d="M4.2 7.2c-1.2 1.8-1.2 4 0 5.8"/>'),
  // Mahjong tile, three of dots
  games: svg('<rect x="5.8" y="3.4" width="12.4" height="17.2" rx="2.4"/><circle class="a" cx="9.3" cy="7.6" r="1.6"/><circle class="a" cx="12" cy="12" r="1.6"/><circle class="a" cx="14.7" cy="16.4" r="1.6"/>'),
  // Paper lantern with tassel
  progress: svg('<path d="M12 2.4v2.5M9.4 4.9h5.2M9.4 16h5.2"/><ellipse cx="12" cy="10.45" rx="7.2" ry="5.55"/><path d="M9.9 5.2c-1.9 2.5-1.9 8 0 10.5M14.1 5.2c1.9 2.5 1.9 8 0 10.5"/><path class="as" d="M12 16v5.4M10 19.4v1.8M14 19.4v1.8"/>'),
  // Abacus: rods and beads, doubling as sliders
  settings: svg('<rect x="3.8" y="4" width="16.4" height="16" rx="2"/><path d="M3.8 8.4h16.4M3.8 12h16.4M3.8 15.6h16.4"/><ellipse class="a" cx="8.2" cy="8.4" rx="2.2" ry="1.45"/><ellipse class="a" cx="15.4" cy="12" rx="2.2" ry="1.45"/><ellipse class="a" cx="10.6" cy="15.6" rx="2.2" ry="1.45"/>'),
};
