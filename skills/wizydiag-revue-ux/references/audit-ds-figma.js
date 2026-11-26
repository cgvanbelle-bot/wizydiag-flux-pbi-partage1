// Audit design system — lecture seule. Coller dans use_figma (fileKey du fichier). Adapter PAGE_ID.
const PAGE_ID = '0:1';
const hex = c => '#' + [c.r, c.g, c.b].map(x => Math.round(x * 255).toString(16).padStart(2, '0')).join('');
const cols = await figma.variables.getLocalVariableCollectionsAsync();
const variables = [];
for (const col of cols) for (const id of col.variableIds) {
  const v = await figma.variables.getVariableByIdAsync(id); if (!v) continue;
  const m = col.modes[0]; let val = v.valuesByMode[m.modeId];
  if (val && val.type === 'VARIABLE_ALIAS') { const a = await figma.variables.getVariableByIdAsync(val.id); val = '→' + (a ? a.name : '?'); }
  else if (val && typeof val === 'object' && 'r' in val) val = hex(val);
  variables.push(col.name + '/' + v.name + '=' + val);
}
const paint = (await figma.getLocalPaintStylesAsync()).map(s => s.name + '=' + s.paints.map(p => p.type === 'SOLID' ? hex(p.color) : p.type).join(','));
const text = (await figma.getLocalTextStylesAsync()).map(s => s.name + '=' + s.fontName.family + ' ' + s.fontName.style + ' ' + s.fontSize);
const page = figma.root.children.find(p => p.id === PAGE_ID);
await figma.setCurrentPageAsync(page);
const txt = page.findAllWithCriteria({types: ['TEXT']});
const fills = page.findAll(n => 'fills' in n && Array.isArray(n.fills) && n.fills.some(f => f.type === 'SOLID'));
const sizes = {}; txt.forEach(t => { const s = typeof t.fontSize === 'number' ? t.fontSize : 'mixte'; sizes[s] = (sizes[s] || 0) + 1; });
const comps = page.findAllWithCriteria({types: ['COMPONENT_SET', 'COMPONENT']}).map(c => c.name);
const badNames = comps.filter(n => /^(Frame|Component|Group|Vector)\b|Variante\d|Propriété \d/.test(n));
const radii = [...new Set(page.findAll(n => typeof n.cornerRadius === 'number' && n.cornerRadius > 0).map(n => n.cornerRadius))].sort((a, b) => a - b);
const gaps = [...new Set(page.findAll(n => n.layoutMode && n.layoutMode !== 'NONE').map(n => n.itemSpacing))].sort((a, b) => a - b);
return { pages: figma.root.children.map(p => p.id + ' ' + p.name), variables, paint, text,
  textStyleApplied: (txt.length - txt.filter(t => !t.textStyleId || t.textStyleId === figma.mixed).length) + '/' + txt.length,
  fillStyleApplied: fills.filter(n => n.fillStyleId).length + '/' + fills.length,
  fontSizes: sizes, components: comps.length, badNames, radii, gaps };
