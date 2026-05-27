/** @type {import('tailwindcss').Config} */
export default {
  // 'class' strategy: dark mode activates when <html class="dark"> is set
  darkMode: 'class',
  
  // Tell Tailwind which files to scan for class names
  // It removes unused CSS in production builds
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  
  theme: {
    extend: {
      colors: {
        // Cybersecurity-style dark palette
        cyber: {
          bg:      '#0a0e1a',   // Darkest — page background
          surface: '#0f1629',   // Cards and panels
          border:  '#1e2d4a',   // Subtle borders
          accent:  '#00d4ff',   // Bright cyan for highlights
        },
        primary: {
          500: '#6366f1',
          600: '#4f46e5',
          700: '#4338ca',
        }
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', 'sans-serif'],
        mono: ['JetBrains Mono', 'monospace'],
      },
      animation: {
        'fade-in':   'fadeIn 0.2s ease-out',
        'slide-in':  'slideIn 0.3s ease-out',
      },
      keyframes: {
        fadeIn:  { '0%': { opacity: '0' }, '100%': { opacity: '1' } },
        slideIn: { '0%': { transform: 'translateX(-10px)', opacity: '0' }, '100%': { transform: 'translateX(0)', opacity: '1' } },
      }
    },
  },
  plugins: [],
}