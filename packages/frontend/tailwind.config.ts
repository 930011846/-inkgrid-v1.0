import type { Config } from "tailwindcss"

export default {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        paper: "#F5F0E8", "paper-warm": "#EDE6D8", "paper-light": "#FAF7F2",
        ink: "#2C2416", "ink-soft": "#4A3F30", "ink-muted": "#8B7B6B",
        cinnabar: "#C83C23", "cinnabar-light": "#FDE8E3",
        jade: "#5B8C5A", "jade-light": "#E8F5E1",
        slate: "#4A6FA5", "slate-light": "#E8EFF7",
      },
      fontFamily: {
        sans: ["-apple-system", "BlinkMacSystemFont", "\"Segoe UI\"", "\"PingFang SC\"",
               "\"Microsoft YaHei\"", "\"Noto Sans CJK SC\"", "\"Helvetica Neue\"", "Arial", "sans-serif"],
      },
      borderRadius: { card: "12px", btn: "8px" },
    },
  },
  plugins: [],
} satisfies Config
