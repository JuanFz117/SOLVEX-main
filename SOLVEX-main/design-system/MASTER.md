# SOLVEX HelpDesk — Design System MASTER

## Product Type
Internal enterprise help desk / ticket management system (SaaS-like)

## Style
- **Pattern:** Clean, professional, utilitarian
- **Style:** Minimal flat with subtle elevation
- **Tone:** Serious, trustworthy, efficient

## Color Tokens
```css
--color-primary: #1a73e8;
--color-primary-dark: #1557b0;
--color-primary-light: #e8f0fe;
--color-success: #28a745;
--color-success-light: #d4edda;
--color-warning: #ffc107;
--color-warning-light: #fff3cd;
--color-danger: #dc3545;
--color-danger-light: #f8d7da;
--color-info: #17a2b8;
--color-bg: #f0f2f5;
--color-sidebar: #1e293b;
--color-text: #1e293b;
--color-text-light: #64748b;
--color-text-white: #f1f5f9;
--color-border: #e2e8f0;
--color-card-bg: #ffffff;
```

## Typography
- **Family:** 'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif
- **Body:** 16px base, 1.5 line-height
- **Scale:** 12 / 14 / 16 / 18 / 24 / 32 px

## Spacing (8px grid)
- `--space-xs: 4px` / `--space-sm: 8px` / `--space-md: 16px` / `--space-lg: 24px` / `--space-xl: 32px`

## Breakpoints
- Mobile: 375px (base)
- Mobile large: 576px
- Tablet: 768px
- Desktop small: 992px
- Desktop: 1200px+

## Elevation
- `--shadow-sm: 0 1px 3px rgba(0,0,0,0.08)`
- `--shadow: 0 2px 8px rgba(0,0,0,0.08)`
- `--shadow-lg: 0 4px 16px rgba(0,0,0,0.12)`

## Radius
- `--radius-sm: 8px`
- `--radius: 12px`
- `--radius-lg: 16px`

## Component Rules

### Metric Cards
- 3-column grid on desktop, 2 on tablet, 1 on mobile
- Icon 56px desktop / 40px mobile
- Value 1.75rem desktop / 1.3rem mobile

### Tables
- Never `white-space: nowrap` on headers
- Priority columns: ID+Motivo+Estado always visible; Prioridad+Fecha tablet+; Tipo+Asignado desktop+
- Use `.table-responsive` wrapper always

### Sidebar
- Fixed 260px on desktop
- Slide overlay on <992px
- Logo with explicit dimensions

### Buttons
- Min touch target 44px height
- Never animating `all`
- Loading spinner + disabled during async

## Anti-Patterns
- No emoji icons (use Bootstrap Icons)
- No `alert()` for user feedback
- No `window-min-width` constraints
- No `transition: all`
- No inline style overrides (use CSS vars)
- No `white-space: nowrap` on table headers
- No custom CSS in Django admin (`base_site.html` must be minimal)
- No `activo` field on Tickets (use `id_estado` for lifecycle management)
- No admin registrations for catalog tables without business value (TipoSoporte, MotivoCierre, Ticket_estado, Ticket_prioridad)
