import type { Config } from "tailwindcss";

export default {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        paper: "#FAF7F2",
        "paper-warm": "#F5F0E8",
        "paper-light": "#FDFBF7",
        ink: "#2C2416",
        "ink-soft": "#4A3F30",
        "ink-muted": "#8B7B6B",
        cinnabar: "#C83C23",
        "cinnabar-light": "#FDE8E3",
        border: "#E0D8C8",
        "border-soft": "#EBE4D4",
      },
      fontFamily: {
        sans: ['"SF Pro Display"', '"Geist Sans"', '"PingFang SC"', '"Hiragino Sans GB"', '"Microsoft YaHei"', "sans-serif"],
        serif: ['"Newsreader"', '"Instrument Serif"', '"Noto Serif CJK SC"', "serif"],
        mono: ['"Geist Mono"', '"SF Mono"', '"JetBrains Mono"', "monospace"],
      },
      borderRadius: { card: "12px", btn: "6px" },
      animation: {
        "fade-in": "fadeIn 600ms cubic-bezier(0.16, 1, 0.3, 1) forwards",
        "pulse-soft": "pulseSoft 2s ease-in-out infinite",
      },
      keyframes: {
        fadeIn: { "0%": { opacity: "0", transform: "translateY(12px)" }, "100%": { opacity: "1", transform: "translateY(0)" } },
        pulseSoft: { "0%, 100%": { opacity: "1" }, "50%": { opacity: "0.5" } },
      },
    },
  },
  plugins: [],
} satisfies Config;
