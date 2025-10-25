/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,jsx,ts,tsx}", // 👈 tells Tailwind to scan these files for class names
  ],
  theme: {
    extend: {},
  },
  plugins: [],
};
