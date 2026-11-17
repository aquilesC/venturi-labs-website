/** @type {import('tailwindcss').Config} */
module.exports = {
  darkMode: 'class',
  content: [
    "./theme/venturi/templates/**/*.html",
    "./content/**/*.md",
  ],
  theme: {
    extend: {
      colors: {
        'venturi-cyan': 'rgb(var(--venturi-cyan) / <alpha-value>)',
        'architecture-indigo': 'rgb(var(--architecture-indigo) / <alpha-value>)',
        'ecosystem-emerald': 'rgb(var(--ecosystem-emerald) / <alpha-value>)',
        'slate-50': '#f8fafc',
        'slate-600': '#475569',
        'slate-900': '#0f172a',
      },
      fontFamily: {
        sans: ['Inter', 'Roboto', 'sans-serif'],
        mono: ['JetBrains Mono', 'Fira Code', 'monospace'],
      },
      transitionDuration: {
        '150': '150ms',
      },
      transitionTimingFunction: {
        'linear': 'linear',
      }
    },
  },
  plugins: [],
}
