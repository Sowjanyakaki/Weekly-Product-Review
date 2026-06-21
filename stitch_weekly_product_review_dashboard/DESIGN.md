---
name: Executive Insight
colors:
  surface: '#f7f9fb'
  surface-dim: '#d8dadc'
  surface-bright: '#f7f9fb'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f2f4f6'
  surface-container: '#eceef0'
  surface-container-high: '#e6e8ea'
  surface-container-highest: '#e0e3e5'
  on-surface: '#191c1e'
  on-surface-variant: '#424656'
  inverse-surface: '#2d3133'
  inverse-on-surface: '#eff1f3'
  outline: '#727687'
  outline-variant: '#c2c6d8'
  surface-tint: '#0054d6'
  primary: '#0050cb'
  on-primary: '#ffffff'
  primary-container: '#0066ff'
  on-primary-container: '#f8f7ff'
  inverse-primary: '#b3c5ff'
  secondary: '#565e74'
  on-secondary: '#ffffff'
  secondary-container: '#dae2fd'
  on-secondary-container: '#5c647a'
  tertiary: '#4b5a70'
  on-tertiary: '#ffffff'
  tertiary-container: '#63738a'
  on-tertiary-container: '#f6f8ff'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#dae1ff'
  primary-fixed-dim: '#b3c5ff'
  on-primary-fixed: '#001849'
  on-primary-fixed-variant: '#003fa4'
  secondary-fixed: '#dae2fd'
  secondary-fixed-dim: '#bec6e0'
  on-secondary-fixed: '#131b2e'
  on-secondary-fixed-variant: '#3f465c'
  tertiary-fixed: '#d3e4fe'
  tertiary-fixed-dim: '#b7c8e1'
  on-tertiary-fixed: '#0b1c30'
  on-tertiary-fixed-variant: '#38485d'
  background: '#f7f9fb'
  on-background: '#191c1e'
  surface-variant: '#e0e3e5'
typography:
  display-kpi:
    fontFamily: Inter
    fontSize: 48px
    fontWeight: '700'
    lineHeight: 56px
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '600'
    lineHeight: 40px
    letterSpacing: -0.01em
  headline-lg-mobile:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  headline-md:
    fontFamily: Inter
    fontSize: 20px
    fontWeight: '600'
    lineHeight: 28px
  body-lg:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  body-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  label-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
    letterSpacing: 0.05em
rounded:
  sm: 0.125rem
  DEFAULT: 0.25rem
  md: 0.375rem
  lg: 0.5rem
  xl: 0.75rem
  full: 9999px
spacing:
  base: 4px
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px
  2xl: 48px
  container-max: 1440px
  gutter: 24px
---

## Brand & Style

The design system is engineered for high-level decision-makers who require immediate clarity from complex datasets. The brand personality is authoritative, precise, and forward-thinking, balancing the stability of traditional corporate aesthetics with the agility of modern SaaS.

The visual style follows a **Corporate / Modern** approach. It prioritizes information density without sacrificing visual breathing room. It utilizes a structured "Information First" hierarchy where data is the protagonist, supported by a neutral, sophisticated backdrop. The emotional response should be one of confidence, control, and analytical focus. High-quality whitespace is used strategically to separate distinct workstreams and KPI clusters, ensuring the executive user is never overwhelmed by the volume of data.

## Colors

The palette is anchored by a deep Navy (`secondary`) and a vibrant Electric Blue (`primary`) for critical actions and focus states. 

- **Primary:** An energetic, professional blue used for call-to-actions, active navigation states, and primary data trendlines.
- **Secondary:** A deep Slate/Navy used for headers, sidebars, and high-level navigation to provide a grounded, authoritative feel.
- **Neutral:** A spectrum of cool grays (Slate) used for borders, secondary text, and background layering.
- **Semantic:** Emerald (Success), Amber (Warning), and Crimson (Danger) are tuned to a professional saturation level—highly visible against white and light gray backgrounds but never neon or distracting.

## Typography

This design system utilizes **Inter** for its exceptional legibility in data-heavy environments and its neutral, systematic character.

A strict hierarchy is maintained to allow for "scanning." **Display KPI** styles are used exclusively for hero numbers. **Labels** use a medium weight and slight tracking (letter spacing) to differentiate them from body text when used in table headers or small metadata tags. 

For mobile views, large display sizes are stepped down to ensure that critical metrics remain visible above the fold without excessive horizontal overflow.

## Layout & Spacing

The layout utilizes a **Fixed Grid** model on desktop to maintain a premium, editorial feel, while transitioning to a **Fluid Grid** on tablet and mobile.

- **Desktop (1440px+):** 12-column grid, 24px gutters, 48px side margins.
- **Tablet (768px - 1439px):** 8-column grid, 16px gutters, 24px side margins.
- **Mobile (Up to 767px):** 4-column grid, 16px gutters, 16px side margins.

Spacing follows a strict 4px/8px linear scale. For data-dense tables, use `sm` (8px) padding. For card containers and page sections, use `lg` (24px) or `xl` (32px) to provide the "generous whitespace" required to prevent cognitive overload.

## Elevation & Depth

The design system uses **Tonal Layers** combined with **Ambient Shadows** to create a structured hierarchy. 

The background is a soft neutral (`#F8FAFC`). Cards sit at a +1 elevation level using a white background and a very subtle, diffused shadow (0px 4px 20px rgba(15, 23, 42, 0.05)). 

Interactive elements like dropdowns or modals sit at a +2 elevation with a slightly more pronounced shadow to indicate focus. Borders are used sparingly; where necessary, a 1px solid stroke in a light slate (`#E2E8F0`) is preferred over heavy shadows to define boundaries in data tables.

## Shapes

The shape language is **Soft**, communicating modern precision. Standard UI components like buttons and input fields use a `0.25rem` (4px) radius. Larger containers, such as dashboard cards and modals, use `rounded-lg` (8px) to soften the professional aesthetic. 

Progress bar tracks and status badges (pills) utilize a fully rounded `rounded-full` style to provide a distinct visual contrast against the more angular, structured layout of the grid.

## Components

### Buttons & Inputs
- **Primary Button:** Solid Electric Blue with white text. 4px border radius.
- **Secondary Button:** Ghost style with 1px Slate-300 border and Slate-900 text.
- **Inputs:** White background, 1px Slate-200 border. On focus, the border transitions to Primary Blue with a subtle 2px outer glow.

### Cards & Data
- **KPI Cards:** White background, 8px radius. Features a large Display KPI number, a small trend Sparkline, and a semantic status badge.
- **Progress Bars:** 8px height. Track is a light gray-blue, filler is Primary Blue or a semantic color based on status.
- **Status Badges:** Small, pill-shaped tags with a subtle tinted background (10% opacity of the semantic color) and a high-contrast label.

### Charts
- **Line/Bar Charts:** Minimalist. No background grid lines unless essential. Use Primary Blue for the main data series and Slate-300 for comparative/historical data.
- **Data Tables:** High density but with 12px vertical padding on rows. Use a subtle hover state (`#F1F5F9`) to help the user track horizontal data points.