export default {
  content: [
    "./templates/**/*.html",
    "./apps/**/*.py",
    "./static/src/**/*.css",
    "../public/**/*.js"
  ],
  theme: {
    extend: {
      boxShadow: {
        soft: "0 20px 60px rgba(8, 13, 30, 0.12)",
      },
      borderRadius: {
        xl: "1.5rem",
      },
    },
  },
  plugins: [],
};
