/** @type {import('tailwindcss').Config} */
export default {
    content: [
        "./index.html",
        "./src/**/*.{js,ts,jsx,tsx}",
    ],
    theme: {
        extend: {
            colors: {
                quantum: {
                    900: '#0f0c29',
                    800: '#302b63',
                    700: '#24243e',
                    accent: '#00f2ff',
                    secondary: '#7b2ff7'
                }
            },
            fontFamily: {
                sans: ['Inter', 'system-ui', 'sans-serif'],
            }
        },
    },
    plugins: [],
}
