/** @type {import('tailwindcss').Config} */

// Apple-style system font stack (Inter loaded from Google Fonts as a Windows/Android fallback).
const appleSans = [
  "-apple-system", "BlinkMacSystemFont", '"SF Pro Display"', '"SF Pro Text"', '"Inter"',
  '"Segoe UI"', "Roboto", '"Helvetica Neue"', "Arial", "sans-serif",
];

export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      /*
       * Color NAMES are unchanged so no component needs editing — only their values
       * were re-tuned for a clean Apple-style dark theme with F1 red as the one strong accent.
       *  - carbon.*   → neutral greys (#0A0A0C background, #141418 cards)
       *  - petronas.* → formerly teal; now a soft white "primary" (Apple's white-pill style)
       *  - f1red.*    → the single strong accent (active states, LIVE, key highlights)
       */
      colors: {
        f1red: {
          DEFAULT: "#E10600",
          hover: "#C00500",
          light: "#FF453A"
        },
        petronas: {
          DEFAULT: "#F5F5F7",
          glow: "#F5F5F7",
          dark: "#C7C7CC",
          light: "#E5E5EA"
        },
        carbon: {
          black: "#0A0A0C",
          950: "#141418",
          900: "#1C1C21",
          850: "#202026",
          800: "#26262D",
          700: "#3A3A42",
          600: "#6E6E76",
          500: "#8E8E93",
          400: "#A1A1A6",
          300: "#C7C7CC",
          200: "#D1D1D6",
          100: "#E5E5EA"
        },
        silver: {
          DEFAULT: "#F5F5F7",
          dark: "#D2D2D7"
        }
      },
      fontFamily: {
        sans: appleSans,
        display: appleSans,
        // "mono" is used for numbers across the app — keep the Apple face with tabular figures.
        mono: appleSans,
        f1: appleSans,
        "f1-bold": appleSans
      },
      fontSize: {
        body: ["16px", { lineHeight: "1.5" }],
      },
      letterSpacing: {
        display: "-0.02em",
      },
      borderRadius: {
        xl: "14px",
        "2xl": "18px",
        "3xl": "22px",
        card: "18px",
      },
      boxShadow: {
        "petronas-glow": "0 1px 2px rgba(0,0,0,0.3), 0 8px 24px -8px rgba(0,0,0,0.6)",
        "f1-glow": "0 0 0 1px rgba(225,6,0,0.35), 0 0 20px rgba(225,6,0,0.25)",
        "glass": "0 1px 1px rgba(0,0,0,0.25), 0 10px 30px -12px rgba(0,0,0,0.65)",
        "card-hover": "0 1px 1px rgba(0,0,0,0.25), 0 18px 40px -14px rgba(0,0,0,0.75)",
      },
      backdropBlur: {
        xs: "2px",
        glass: "20px"
      },
      transitionTimingFunction: {
        apple: "cubic-bezier(0.22, 1, 0.36, 1)",
      },
      transitionDuration: {
        fast: "150ms",
        base: "250ms",
        slow: "450ms",
      },
      animation: {
        // 'backwards' fill: no transform is left behind after the animation (keeps fixed modals/toasts working)
        "fade-in-up": "fadeInUp 0.4s cubic-bezier(0.22, 1, 0.36, 1) backwards",
        "pulse-slow": "pulse 3s cubic-bezier(0.4, 0, 0.6, 1) infinite",
        "shimmer": "shimmer 1.6s cubic-bezier(0.4, 0, 0.6, 1) infinite",
        "live-glow": "liveGlow 2s ease-in-out infinite",
      },
      keyframes: {
        fadeInUp: {
          "0%": { opacity: "0", transform: "translateY(12px)" },
          "100%": { opacity: "1", transform: "translateY(0)" }
        },
        shimmer: {
          "0%": { transform: "translateX(-100%)" },
          "100%": { transform: "translateX(100%)" }
        },
        liveGlow: {
          "0%, 100%": { boxShadow: "0 0 0 0 rgba(225,6,0,0.45)" },
          "50%": { boxShadow: "0 0 0 6px rgba(225,6,0,0), 0 0 18px rgba(225,6,0,0.35)" }
        }
      }
    },
  },
  plugins: [],
}
