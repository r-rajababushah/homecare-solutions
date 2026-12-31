# HomeCare Solutions design

The design uses a quiet, system-native interface for English and Nepali. The
published homepage and floating Services window were reviewed on 31 December
2026. The new palette is a design choice for this site.

## Colors

| Role | Light | Dark |
| --- | --- | --- |
| Page | `#f5f5f7` | `#1c1c1e` |
| Surface | `#ffffff` | `#2c2c2e` |
| Text | `#1d1d1f` | `#f5f5f7` |
| Secondary text | `#626267` | `#b4b4bb` |
| Borders | `#d2d2d7` | `#515156` |
| Links and actions | `#00685e` | `#83d8c8` |

Teal marks interactive elements and the current service. Red and amber remain
available for warnings and errors. WhatsApp uses green. The floating Services
window retains its existing multicolor service cards and settings palette.

## Layout and behavior

- Use system fonts with Devanagari fallbacks and respect the selected appearance.
- The homepage has one stable page heading and a service title that follows the
  current card. Cards link directly to their service pages.
- Hover or focus selects a card on desktop. Touch and trackpads scroll the
  carousel naturally. Arrow keys also select cards when the carousel is focused.
- Common issues and the WhatsApp message follow the selected service.
- Keep the floating dock available for Home, Call, WhatsApp and Services.
- The Services window contains a horizontal list and language and appearance
  settings. The header’s Areas link opens the area directory.

Shared styles live in `assets/css/style.css` and behavior in
`assets/js/main.js`.
