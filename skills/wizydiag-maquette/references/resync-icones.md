# Remettre à jour les icônes depuis Figma

À faire quand l'utilisateur dit que des icônes ont changé ou ont été ajoutées dans « Design 2026 — WizyDiag » (fileKey `hBqPJPVyzOgG7TfoGLCVgR`, page ② Icônes, node `1:2`).

1. `create_session` sur le fileKey, puis `use_figma` (skill figma-use) avec le script ci-dessous. Faire **un appel par tranche** de 70 composants (START/END), en parallèle, car le retour est limité à 48000 octets.
2. Chaque ligne renvoyée = `nom|idFigma|flags|corpsSVG` (flags : `m` mono, `c` couleurs, `vb=` si le viewBox n'est pas 24×24).
3. Regénérer `assets/icones.svg` et `references/icones-index.md` : un `<symbol>` par icône, `fill='black'` remplacé par `currentColor`, doublons (même nom + même dessin) supprimés, noms `icône/x` → `nav-x`.
4. Comparer à l'ancien index et dire à l'utilisateur : icônes ajoutées / modifiées / supprimées.

```js
const START = 0, END = 70;
const page = await figma.getNodeByIdAsync('1:2');
await figma.setCurrentPageAsync(page);
const comps = page.findAllWithCriteria({ types: ['COMPONENT'] }).slice(START, END);
const lines = [];
for (const c of comps) {
  let svg; try { svg = await c.exportAsync({ format: 'SVG_STRING' }); } catch (e) { continue; }
  const vb = (svg.match(/viewBox="([^"]+)"/) || [])[1] || '';
  let body = svg.replace(/^<svg[^>]*>\s*/, '').replace(/\s*<\/svg>\s*$/, '').replace(/\n/g, '');
  const fills = new Set(body.match(/fill="#[0-9A-Fa-f]{3,8}"/g) || []);
  const mono = fills.size <= 1 && !/stroke=/.test(body);
  if (mono) body = body.replace(/ fill="#[0-9A-Fa-f]{3,8}"/g, '');
  body = body.replace(/(\d+\.\d{2})\d+/g, '$1').replace(/"/g, "'");
  const flags = (mono ? 'm' : 'c') + (vb && vb !== '0 0 24 24' ? ' vb=' + vb : '');
  lines.push([c.name, c.id, flags, body].join('|'));
}
return lines.join('\n');
```
Continuer avec les tranches suivantes jusqu'à ce qu'une tranche revienne vide.
