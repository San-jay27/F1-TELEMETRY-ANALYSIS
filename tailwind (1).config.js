/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        // Theme Colors
        f1red: {
          DEFAULT: "#E10600",
          hover: "#B30500",
          light: "#FF2620"
        },
        petronas: {
          DEFAULT: "#00A19B",
          glow: "#27F4D2",
          dark: "#006C68",
          light: "#66C7C3"
        },
        // Mercedes/Carbon Dark Palette
        carbon: {
          black: "#0A0B0D",      // deep pitch background
          950: "#0F1014",        // cards and navbar base
          900: "#14171E",        // cards secondary
          800: "#1F232D",        // hover outlines
          700: "#2F3545",        // borders
          600: "#4D566F",        // muted text
          500: "#7F8A9F"         // standard text
        },
        silver: {
          DEFAULT: "#E6E8EA",
          dark: "#B8BCC0"
        }
      },
      fontFamily: {
        f1: ["F1-Regular", "Inter", "system-ui", "sans-serif"],
        "f1-bold": ["F1-Bold", "Inter", "system-ui", "sans-serif"]
      },
      boxShadow: {
        "petronas-glow": "0 0 15px rgba(39, 244, 210, 0.15)",
        "f1-glow": "0 0 15px rgba(225, 6, 0, 0.15)",
        "glass": "0 8px 32px 0 rgba(0, 0, 0, 0.37)"
      },
      backdropBlur: {
        xs: "2px"
      },
      animation: {
        "fade-in-up": "fadeInUp 0.6s cubic-bezier(0.16, 1, 0.3, 1) forwards",
        "pulse-slow": "pulse 3s cubic-bezier(0.4, 0, 0.6, 1) infinite",
        "shimmer": "shimmer 2.5s infinite"
      },
      keyframes: {
        fadeInUp: {
          "0%": { opacity: "0", transform: "translateY(12px)" },
          "100%": { opacity: "1", transform: "translateY(0)" }
        },
        shimmer: {
          "100%": { transform: "translateX(100%)" }
        }
      }
    },
  },
  plugins: [],
}
